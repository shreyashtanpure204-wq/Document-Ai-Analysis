# AI Document Assistant 📄🤖

An AI-powered document analysis application built using **Python, Streamlit, PyMuPDF, and OpenAI**. The application helps users analyze PDF documents, generate summaries, extract key insights, review calculations, and ask follow-up questions through an AI-powered interface.

## 🚀 Features

- **PDF Upload:** Upload PDF documents for analysis.
- **AI-Powered Summarization:** Generate concise summaries of document content.
- **Key Insights Extraction:** Identify important information and findings.
- **Document Analysis:** Ask questions about the uploaded document.
- **Follow-up Questions:** Continue the conversation to explore specific sections or findings.
- **Calculation Review:** Review calculations and numerical information present in documents.
- **Interactive Interface:** Use a Streamlit-based web application.
- **Secure API Configuration:** Store the OpenAI API key in environment variables.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and processing |
| Streamlit | Web interface |
| PyMuPDF | PDF text extraction |
| OpenAI API | AI-powered document analysis |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control and source code management |

## 📂 Project Structure

```text
Document-Ai-Analysis/
│
├── app.py                # Main Streamlit application
├── test_openai.py        # OpenAI API connection test
├── requirements.txt      # Python dependencies
├── company logo.webp     # Application branding
├── .gitignore            # Files excluded from Git
├── .env                  # API configuration (not uploaded)
└── README.md             # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shreyashtanpure204-wq/Document-Ai-Analysis.git
```

### 2. Open the project directory

```bash
cd Document-Ai-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the OpenAI API key

Create a `.env` file in the project root directory and add your API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Replace the placeholder with your own OpenAI API key.

**Security:** Never commit or upload your `.env` file or expose your API key in source code.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the application.

## 🧪 Test the OpenAI Connection

To test the API connection, run:

```bash
python test_openai.py
```

Ensure your `.env` file contains a valid API key before running the test.

## 💡 How It Works

1. Launch the application.
2. Upload a PDF document.
3. The application extracts available text from the document using PyMuPDF.
4. The extracted content is processed for AI-powered analysis.
5. Review the generated summary and key insights.
6. Ask follow-up questions to explore the document further.

*Actual functionality depends on the implementation in `app.py`.*

## 🔐 Security and Privacy

- Keep API credentials in environment variables.
- Exclude `.env` and virtual environment folders from Git using `.gitignore`.
- Do not upload confidential company documents or sensitive business information to an unapproved AI service.
- Use authorized data sources and follow applicable data security policies.

## 🔮 Future Enhancements

Potential improvements include:

- Support for additional document formats.
- Structured data extraction and export.
- Document comparison and cross-document analysis.
- Advanced question answering with source references.
- Document analytics dashboard.
- Deployment as a cloud-hosted application.

## 👨‍💻 Author

**Shreyash Tanpure**

GitHub: [@shreyashtanpure204-wq](https://github.com/shreyashtanpure204-wq)

## 📄 License

Choose and add an appropriate open-source license before distributing this project publicly. Until then, no open-source license is specified.
