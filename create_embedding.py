from embedding_qdrant import QdrantEmbedding
from extract_image import clean_text, extract_image, extract_text, reset_folder
from static import (
    DOCX_FOLDER_PATH,
    IMAGES_FOLDER_PATH
)

docx_path = DOCX_FOLDER_PATH / "tailieu.docx"
qdrant = QdrantEmbedding()

reset_folder(IMAGES_FOLDER_PATH)
print("Reset image folder")
extract_image(docx_path,IMAGES_FOLDER_PATH)
print("Extract image folder")
long_text_string = clean_text(extract_text(docx_path))
print("Extract text")
qdrant.embed_and_store(long_text_string,docx_path)
print("Create successfully")