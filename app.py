import os
import uuid
import threading
from flask import Flask, render_template, request, redirect, url_for, jsonify
from werkzeug.utils import secure_filename
from config import Config
from functions import allowed_file, process_echocardiogram, tasks_db

app = Flask(__name__)
app.config.from_object(Config)

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('index.html', error="No file part in the request.")
        
        file = request.files['file']
        if file.filename == '':
            return render_template('index.html', error="No file selected.")
        
        if file and allowed_file(file.filename, app.config['ALLOWED_EXTENSIONS']):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Generate unique task ID and start background thread
            task_id = str(uuid.uuid4())
            thread = threading.Thread(target=process_echocardiogram, args=(task_id, filepath, filename))
            thread.start()
            
            return redirect(url_for('processing', task_id=task_id))
        else:
            return render_template('index.html', error="Invalid file type. Please upload .avi, .mp4, or .csv files.")
            
    return render_template('index.html')

@app.route('/processing/<task_id>')
def processing(task_id):
    if task_id not in tasks_db:
        return redirect(url_for('index'))
    return render_template('processing.html', task_id=task_id)

@app.route('/status/<task_id>')
def status(task_id):
    if task_id not in tasks_db:
        return jsonify({"status": "error", "message": "Task not found."})
    return jsonify(tasks_db[task_id])

@app.route('/results/<task_id>')
def results(task_id):
    if task_id not in tasks_db or tasks_db[task_id]['status'] != 'completed':
        return redirect(url_for('index'))
    return render_template('results.html', results=tasks_db[task_id]['results'])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)