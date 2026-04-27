from flask import Flask, request, redirect, url_for

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    task_list = ""
    for i, t in enumerate(tasks):
        task_list += f"<li>{t} <a href='/delete/{i}' class='delete-btn'>✖</a></li>"

    return f'''
    <html>
    <head>
        <title>Todo App</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: #333;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }}

            .container {{
                background: white;
                padding: 25px;
                border-radius: 15px;
                width: 350px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
                text-align: center;
            }}

            h1 {{
                margin-bottom: 20px;
            }}

            form {{
                display: flex;
                gap: 10px;
                margin-bottom: 20px;
            }}

            input {{
                flex: 1;
                padding: 10px;
                border-radius: 8px;
                border: 1px solid #ccc;
                outline: none;
            }}

            input:focus {{
                border-color: #667eea;
            }}

            button {{
                padding: 10px 15px;
                border: none;
                border-radius: 8px;
                background: #667eea;
                color: white;
                cursor: pointer;
                transition: 0.3s;
            }}

            button:hover {{
                background: #5a67d8;
            }}

            ul {{
                list-style: none;
                padding: 0;
            }}

            li {{
                background: #f4f4f4;
                padding: 10px;
                margin-bottom: 10px;
                border-radius: 8px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}

            .delete-btn {{
                text-decoration: none;
                color: white;
                background: #e53e3e;
                padding: 5px 10px;
                border-radius: 6px;
                font-size: 12px;
                transition: 0.3s;
            }}

            .delete-btn:hover {{
                background: #c53030;
            }}
        </style>
    </head>

    <body>
        <div class="container">
            <h1>📝 Todo App</h1>

            <form action="/add" method="post">
                <input name="task" placeholder="Enter task..." required>
                <button type="submit">Add</button>
            </form>

            <ul>
                {task_list if task_list else "<p>No tasks yet</p>"}
            </ul>
        </div>
    </body>
    </html>
    '''

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect(url_for('index'))

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)