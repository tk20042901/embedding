from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

DOCX_FOLDER_PATH = BASE_DIR / "docx"
IMAGES_FOLDER_PATH = BASE_DIR / "media"
COLLECTION_NAME = "my_document_collection"
QDRANT_URL = "http://localhost:6333"