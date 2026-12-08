
# StudyAI – Study Material Upload and Content Processing Module

## Project Overview
StudyAI is an AI-powered personalized learning and assessment platform. This module allows students to upload study materials in PDF, DOCX, and TXT formats. It extracts text from uploaded documents, validates the content, and stores the processed study materials.

## Features
- Upload PDF, DOCX, and TXT files.
- Extract text from uploaded documents.
- Paste study material directly.
- Validate file formats and content.
- Generate unique material IDs.
- Store extracted content in Firebase Firestore.
- Support local JSON storage as a fallback.
- Retrieve and display uploaded materials.

## Technologies Used
- Python
- Flask
- PyPDF2
- python-docx
- Firebase Firestore
- JSON
- REST API

## Project Structure

```text
StudyAI-Material-Upload/
│
├── backend/
│   ├── app.py
│   ├── text_extractor.py
│   ├── storage.py
│   ├── requirements.txt
│   ├── .env.example
│   └── uploads/
│
├── README.md
├── .gitignore
└── info.txt
```

## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/yourusername/StudyAI-Material-Upload.git
cd StudyAI-Material-Upload
```

### Step 2: Create a virtual environment

```bash
cd backend
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment

Create a `.env` file using `.env.example`.

For local JSON storage:

```env
FIRESTORE_ENABLED=false
PORT=5000
```

### Step 5: Run the application

```bash
python app.py
```

The Flask server runs at:

http://127.0.0.1:5000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API home |
| POST | /api/materials/upload | Upload study material |
| POST | /api/materials/text | Submit pasted text |
| GET | /api/materials | Retrieve all materials |
| GET | /api/materials/<material_id> | Retrieve one material |

## Uploading Study Material

Use Postman:

1. Select POST.
2. Enter `http://127.0.0.1:5000/api/materials/upload`.
3. Select Body → form-data.
4. Add key `file`.
5. Change the field type to File.
6. Select a PDF, DOCX, or TXT file.
7. Click Send.

## Sample JSON Input

```json
{
  "title": "Data Science Notes",
  "text": "Data Science combines statistics, programming and domain knowledge."
}
```

Send this to:

`POST /api/materials/text`

## Storage

The application supports:
- Local JSON storage using materials.json.
- Firebase Firestore using the Firebase Admin SDK.

## Limitations
- Scanned PDFs requiring OCR are not supported.
- Maximum upload size is 15 MB.
- Authentication is not implemented in this development version.

## Expected Outcome

Students can upload study materials, extract readable text, and store the processed content for further AI-based summary, flashcard, and quiz generation.

## Author
StudyAI Project Team
