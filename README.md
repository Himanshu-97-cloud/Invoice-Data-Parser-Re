# 📄 AI Invoice Data Parser

An AI-powered application that extracts important information from invoice images and PDFs and converts it into a structured Excel file.

The project uses OCR for text extraction and a locally running LLM for organizing invoice data.

## 🚀 Features

- Upload invoice images (JPG, JPEG, PNG) and PDFs.
- Extract text using OCR.
- Process invoice text using the Qwen2.5 LLM.
- Extract invoice number, date, seller name, client name, and total gross worth.
- Convert extracted information into an Excel file.
- Preview extracted data and download the Excel file through Streamlit.

## 🛠️ Tech Stack

- **Python**: Backend processing
- **FastAPI**: REST API
- **Streamlit**: User interface
- **Pytesseract**: OCR text extraction
- **Ollama (Qwen2.5:7b)**: Local LLM
- **Pandas & OpenPyXL**: Excel generation
- **pdf2image**: PDF-to-image conversion

## 📁 Project Structure

```text
AI-Data-Parser/
│
├── backend/
│   ├── app.py          # FastAPI endpoints
│   ├── main.py         # LLM processing and Excel generation
│   ├── extract.py      # OCR and text extraction
│   └── ui.py           # Streamlit interface
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Himanshu-97-cloud/Invoice-Data-Parser-Re
cd AI-Data-Parser
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** Tesseract OCR and Poppler must also be installed and configured for OCR and PDF processing.

### 3. Install and Set Up Ollama

Download Ollama from [ollama.com](https://ollama.com).

Pull the required model:

```bash
ollama pull qwen2.5:7b
```

Make sure Ollama is running locally.

### 4. Start FastAPI

From the project root:

```bash
uvicorn backend.app:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start Streamlit

Open another terminal:

```bash
streamlit run backend/ui.py
```

Open:

```text
http://localhost:8501
```

## 🔄 How It Works

1. Upload an invoice image or PDF through Streamlit.
2. Streamlit sends the file to FastAPI.
3. OCR extracts text from the invoice.
4. Qwen2.5 processes the extracted text into structured JSON.
5. Pandas converts the JSON into an Excel file.
6. Preview and download the generated Excel file.

## 📌 Note

This project uses a **locally running Ollama model**. Users must install Ollama and download the Qwen2.5 model before using the application.

## 👨‍💻 Author

**Himanshu Pal**

---

⭐ If you find this project useful, consider starring the repository!
