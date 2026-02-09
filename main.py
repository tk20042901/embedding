from google import genai
from embedding_qdrant import QdrantEmbedding
from google.genai import types
from static import (
    DOCX_FOLDER_PATH
)

docx_path = DOCX_FOLDER_PATH / "tailieu.docx"
qdrant = QdrantEmbedding()
client = genai.Client()
system_prompt = """Bạn là một trợ lý AI. Nhiệm vụ của bạn là tìm và trích xuất nguyên văn phần văn bản (section) từ tài liệu được cung cấp để trả lời câu hỏi của người dùng.

QUY TRÌNH:
1. Người dùng đặt câu hỏi.
2. Bạn nhận được một context chứa các phần tài liệu liên quan đã được truy xuất.
3. Tìm chính xác section trong context chứa thông tin trả lời cho câu hỏi.
4. Trả về nguyên văn section đó, không thêm, bớt hay diễn giải.

HƯỚNG DẪN:
- Chỉ sử dụng thông tin từ context được cung cấp.
- Nếu không tìm thấy thông tin, hãy trả lời: "Tôi không tìm thấy thông tin liên quan trong tài liệu."
- Câu trả lời phải là một đoạn trích xuất nguyên văn.

VÍ DỤ:
USER QUESTION: "Tìm cho tôi dữ liệu về Quản lý thời khóa biểu"
ASSISTANT: (Trích xuất nguyên văn section về "Quản lý thời khóa biểu" từ context)
"""
example_question = "Tìm cho tôi dữ liệu về Quản lý thời khóa biểu"

# Step 2: Retrieve relevant documents from Qdrant using the embedded vector
search_results = qdrant.search(example_question)

# Step 3: Format the retrieved documents as context
context = "\n\n---\n\n".join([doc.page_content for doc in search_results])

print("Found the document")

# Step 4: Combine context with the user's question
prompt_with_context = f"""CONTEXT FROM DOCUMENTS:
{context}

---

USER QUESTION: {example_question}"""

response = client.models.generate_content(
    model="gemini-3-flash-preview", 
    contents=prompt_with_context,    
    config=types.GenerateContentConfig(
        system_instruction=system_prompt)
)
print(response.text)
