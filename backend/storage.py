import json
import os
import uuid
from datetime import datetime, timezone

FIRESTORE_ENABLED = (
    os.getenv("FIRESTORE_ENABLED", "false").lower() == "true"
)

JSON_PATH = os.path.join(
    os.path.dirname(__file__),
    "materials.json"
)

def firestore_collection():

    import firebase_admin
    from firebase_admin import credentials, firestore

    if not firebase_admin._apps:

        credentials_path = os.getenv("FIREBASE_CREDENTIALS")

        if not credentials_path:
            raise RuntimeError(
                "Firebase credentials path is missing"
            )

        cred = credentials.Certificate(credentials_path)

        firebase_admin.initialize_app(cred)

    db = firestore.client()

    return db.collection("study_materials")

def read_json():

    if not os.path.exists(JSON_PATH):
        return []

    with open(JSON_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def write_json(materials):

    with open(JSON_PATH, "w", encoding="utf-8") as file:
        json.dump(
            materials,
            file,
            indent=4,
            ensure_ascii=False
        )

def save_material(title, source_type, content):

    material = {
        "material_id": str(uuid.uuid4()),
        "title": title,
        "source_type": source_type,
        "content": content,
        "character_count": len(content),
        "created_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    if FIRESTORE_ENABLED:

        firestore_collection().document(
            material["material_id"]
        ).set(material)

    else:

        materials = read_json()
        materials.append(material)
        write_json(materials)

    response = material.copy()
    response.pop("content")

    return response

def get_material(material_id):

    if FIRESTORE_ENABLED:

        document = firestore_collection().document(
            material_id
        ).get()

        if document.exists:
            return document.to_dict()

        return None

    materials = read_json()

    for material in materials:

        if material["material_id"] == material_id:
            return material

    return None

def list_materials():

    if FIRESTORE_ENABLED:

        documents = firestore_collection().stream()

        return [
            document.to_dict()
            for document in documents
        ]

    materials = read_json()

    return [
        {
            key: value
            for key, value in material.items()
            if key != "content"
        }
        for material in materials
    ]