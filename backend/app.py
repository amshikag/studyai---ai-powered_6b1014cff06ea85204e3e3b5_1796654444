
from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from docx import Document
from pathlib import Path
from datetime import datetime
import json
import uuid
import os

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
DATA_FILE = BASE_DIR / "materials.json"

UPLOAD_FOLDER.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text(filepath):
    extension = filepath.suffix.lower()

    if extension == ".txt":
        return filepath.read_text(encoding="utf-8-sig")

    elif extension == ".pdf":
        reader = PdfReader(str(filepath))
        return "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    elif extension == ".docx":
        document = Document(str(filepath))
        return "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

    return ""

def save_material(material):
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            materials = json.load(file)
    else:
        materials = []

    materials.append(material)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(materials, file, indent=4)

@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/api/materials/upload", methods=["POST"])
def upload_material():
    if "file" not in request.files:
        return jsonify({"error": "No file selected"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Only PDF, DOCX and TXT files are allowed"}), 400

    filename = secure_filename(file.filename)
    filepath = UPLOAD_FOLDER / filename

    file.save(filepath)

    try:
        content = extract_text(filepath)

        material = {
            "material_id": str(uuid.uuid4()),
            "title": filename,
            "source_type": filepath.suffix.lower(),
            "content": content,
            "character_count": len(content),
            "created_at": datetime.now().isoformat()
        }

        save_material(material)

        return jsonify({
            "message": "Material uploaded successfully!",
            "material": material
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        if filepath.exists():
            os.remove(filepath)

@app.route("/api/materials", methods=["GET"])
def get_materials():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            materials = json.load(file)
    else:
        materials = []

    return jsonify(materials)

@app.route("/api/materials/<material_id>", methods=["GET"])
def get_material(material_id):
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            materials = json.load(file)
    else:
        materials = []

    for material in materials:
        if material["material_id"] == material_id:
            return jsonify(material)

    return jsonify({"error": "Material not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5000)