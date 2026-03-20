from flask import render_template, request, redirect, url_for, jsonify
from app import app
from datetime import datetime

# 内存存储
todos = []
notes = []
todo_id = 1
note_id = 1

@app.route('/')
def index():
    return render_template('index.html', todos=todos, notes=notes, datetime=datetime)

# Todo routes
@app.route('/todo/add', methods=['POST'])
def add_todo():
    global todo_id
    data = request.json
    new_todo = {
        'id': todo_id,
        'title': data['title'],
        'description': data.get('description'),
        'completed': False,
        'priority': data.get('priority', 'medium'),
        'created_at': datetime.now(),
        'due_date': datetime.fromisoformat(data['due_date']) if data.get('due_date') else None,
        'color': data.get('color', '#f9fafb')
    }
    todos.append(new_todo)
    todo_id += 1
    return jsonify({
        'id': new_todo['id'],
        'title': new_todo['title'],
        'description': new_todo['description'],
        'completed': new_todo['completed'],
        'priority': new_todo['priority'],
        'created_at': new_todo['created_at'].isoformat(),
        'due_date': new_todo['due_date'].isoformat() if new_todo['due_date'] else None,
        'color': new_todo['color']
    })

@app.route('/todo/complete/<int:todo_id>', methods=['POST'])
def complete_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']
            return jsonify({'completed': todo['completed']})
    return jsonify({'error': 'Todo not found'}), 404

@app.route('/todo/update/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            data = request.json
            todo['title'] = data['title']
            todo['description'] = data.get('description')
            todo['priority'] = data.get('priority', 'medium')
            todo['due_date'] = datetime.fromisoformat(data['due_date']) if data.get('due_date') else None
            todo['color'] = data.get('color', '#f9fafb')
            return jsonify({
                'id': todo['id'],
                'title': todo['title'],
                'description': todo['description'],
                'completed': todo['completed'],
                'priority': todo['priority'],
                'due_date': todo['due_date'].isoformat() if todo['due_date'] else None,
                'color': todo['color']
            })
    return jsonify({'error': 'Todo not found'}), 404

@app.route('/todo/delete/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    todos = [todo for todo in todos if todo['id'] != todo_id]
    return jsonify({'success': True})

# Note routes
@app.route('/note/add', methods=['POST'])
def add_note():
    global note_id
    data = request.json
    new_note = {
        'id': note_id,
        'title': data['title'],
        'content': data['content'],
        'created_at': datetime.now(),
        'updated_at': datetime.now()
    }
    notes.append(new_note)
    note_id += 1
    return jsonify({
        'id': new_note['id'],
        'title': new_note['title'],
        'content': new_note['content'],
        'created_at': new_note['created_at'].isoformat(),
        'updated_at': new_note['updated_at'].isoformat()
    })

@app.route('/note/update/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    for note in notes:
        if note['id'] == note_id:
            data = request.json
            note['title'] = data['title']
            note['content'] = data['content']
            note['updated_at'] = datetime.now()
            return jsonify({
                'id': note['id'],
                'title': note['title'],
                'content': note['content'],
                'updated_at': note['updated_at'].isoformat()
            })
    return jsonify({'error': 'Note not found'}), 404

@app.route('/note/delete/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    global notes
    notes = [note for note in notes if note['id'] != note_id]
    return jsonify({'success': True})