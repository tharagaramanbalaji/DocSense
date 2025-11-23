# DocuSense - AI Document Q&A

DocuSense is a web application that allows you to upload documents (PDF, DOCX, PPTX) and ask questions about their content using Google's Gemini AI model.

## Features

- **Multi-Format Support**: Upload and process PDF, DOCX, and PPTX files.
- **Semantic Search**: Uses FAISS and sentence embeddings to find the most relevant context for your questions.
- **AI-Powered Answers**: Integrates with the Gemini API to provide natural language answers.
- **Simple Web Interface**: Easy-to-use frontend for uploading files and asking questions.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd docsense
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a file named `.env` in the project root and add your Google Gemini API key:
    ```
    GEMINI_API_KEY=your_api_key_here
    ```

## Usage

1.  **Run the Flask application:**
    ```bash
    python app.py
    ```

2.  **Open your browser:**
    Navigate to `http://127.0.0.1:5000`.

3.  **Use the App:**
    - Upload a document.
    - Wait for the "File processed successfully" message.
    - Ask a question in the text area and click "Ask".