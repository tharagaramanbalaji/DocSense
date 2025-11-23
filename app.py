from flask import Flask, request, jsonify, render_template_string, send_from_directory
from flask_cors import CORS
from PyPDF2 import PdfReader
from docx import Document
from pptx import Presentation
from sentence_transformers import SentenceTransformer
import faiss
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Store texts and embeddings
texts = []
embeddings = []
index = None  # Initialize index as None

# Configure Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)
model_gemini = genai.GenerativeModel('gemini-2.5-flash')

def extract_text(file):
    filename = file.filename
    if filename.endswith(".pdf"):
        reader = PdfReader(file)
        return "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    elif filename.endswith(".docx"):
        doc = Document(file)
        return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
    elif filename.endswith(".pptx"):
        ppt = Presentation(file)
        text_runs = []
        for slide in ppt.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text_runs.append(shape.text)
        return "\n".join(text_runs)
    return ""

def create_faiss_index(embedding_list):
    dim = len(embedding_list[0])
    index = faiss.IndexFlatL2(dim)
    index.add(embedding_list)
    return index

@app.route("/upload", methods=["POST"])
def upload():
    global texts, embeddings, index
    file = request.files["file"]
    raw_text = extract_text(file)
    texts = raw_text.split("\n")
    embeddings = model.encode(texts)
    index = create_faiss_index(embeddings)
    return jsonify({"message": "File processed successfully", "chunks": len(texts)})

@app.route("/ask", methods=["POST"])
def ask():
    if index is None:
        return jsonify({"error": "Please upload a document first"}), 400
        
    question = request.json["question"]
    q_embedding = model.encode([question])
    _, I = index.search(q_embedding, 3)
    context = "\n".join([texts[i] for i in I[0]])
    
    prompt = f"""Based on the following context, please answer the question. If the answer cannot be found in the context, say "I cannot find the answer in the provided context."

Context: {context}

Question: {question}"""

    response = model_gemini.generate_content(prompt)
    answer = response.text
    return jsonify({"answer": answer})

@app.route("/")
def home():
    return send_from_directory('frontend', 'index.html')

if __name__ == "__main__":
    app.run(debug=True)
