from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load captions into a dictionary
def load_captions(captions_file):
    captions_dict = {}
    with open(captions_file, 'r') as f:
        for line in f:
            if '\t' in line:
                filename, caption = line.strip().split('\t', 1)
            else:
                filename, caption = line.strip().split(' ', 1)
            captions_dict[filename.strip()] = caption.strip()
    return captions_dict

captions_dict = load_captions('cleaned_captions.txt')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['image']
        if file:
            filename = secure_filename(file.filename)
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(image_path)

            caption = captions_dict.get(filename, "No caption found for this image.")
            return render_template('index.html', image_url=image_path, caption=caption)
    return render_template('index.html', image_url=None, caption=None)

if __name__ == '__main__':
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)
