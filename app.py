import os
from flask import Flask, request, jsonify, send_from_directory
from parser import parse_mbox
from werkzeug.utils import secure_filename

app = Flask(__name__, static_folder="static")
app.config['UPLOAD_FOLDER'] = "/tmp"

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    if 'mbox_file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['mbox_file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        try:
            results = parse_mbox(filepath)
            os.remove(filepath) # Clean up the uploaded mbox
            return jsonify(results)
        except Exception as e:
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
