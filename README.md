# 📄 Invoice Parser

An AI-powered Invoice Parser built with Streamlit and Google's Gemini API. This application allows users to extract structured data from invoice PDFs and images, with the ability to view and export the data in multiple formats.

## 🎥 Demo video 


https://github.com/user-attachments/assets/5454e0e3-c3f2-4559-ae8e-da1cfc6ef2a5



## ✨ Features

- 📝 Extract data from PDF invoices and images
- 🔄 Convert extracted data to structured JSON
- 📊 View data in tabular format
- 📥 Export to CSV or Excel
- 🎨 Modern, user-friendly interface
- 🚀 Powered by Google's Gemini API

## 🛠️ Setup

### Prerequisites

- Python 3.9+
- uv (Python package installer)

### Installation

1. Clone the repository:
   ```bash
   git clone [url]
   cd Invoice-parser
   ```

2. Install uv if you haven't already:
   ```bash
   pip install uv
   ```

3. Create and activate a virtual environment using uv:
   ```bash
   uv venv
   # On Windows
   .venv\Scripts\activate
   # On Unix/MacOS
   source .venv/bin/activate
   ```

4. Install dependencies using uv:
   ```bash
   uv sync
   ```

5. Configure your API keys:
   - Create a `config.py` file in the `config` directory
   - Add your Gemini API key:
     ```python
     class Config:
         GEMINI_API_KEY = "your-api-key-here"
     ```

## 🚀 Running the Application

1. Navigate to the project directory:
   ```bash
   cd src
   ```

2. Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```

3. Open your browser and go to `http://localhost:8501`

## 🔧 Project Structure

```
Invoice-parser/
├── config/
│   └── config.py        # Configuration settings
├── src/
│   ├── app.py           # Main Streamlit application
│   ├── helper.py        # Utility functions
│   └── style.py         # CSS styles
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```


## 📱 Usage

1. **Extract Invoice Data:**
   - Upload a PDF or image file containing an invoice
   - Click "Extract Invoice Data"
   - View the extracted JSON data
   - Download the JSON file

2. **View as Table:**
   - Upload the previously downloaded JSON file
   - View data in a tabular format
   - Export to CSV or Excel format




