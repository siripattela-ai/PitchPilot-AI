# 🚀 PitchPilot AI

PitchPilot AI is an AI-powered cold email generator that analyzes job postings and creates personalized professional outreach emails.

The application extracts job requirements from a given URL, identifies relevant skills, retrieves matching portfolio links using vector similarity search, and generates a customized cold email.

## ✨ Features

- Scrapes job posting content from a URL
- Extracts structured job information using an LLM
- Detects role, experience, skills, and job description
- Retrieves relevant portfolio links using ChromaDB
- Generates personalized professional cold emails
- Supports multiple professional email tones
- Supports concise, standard, and detailed email lengths
- Allows custom sender and company information
- Displays extracted job intelligence
- Downloads generated emails as text files
- Includes URL validation and error handling

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Groq API
- Llama 3.3
- ChromaDB
- Pandas
- BeautifulSoup
- WebBaseLoader

## 🔄 How It Works

1. The user enters a job posting URL.
2. The application scrapes and cleans the webpage content.
3. The LLM extracts structured job information.
4. ChromaDB performs semantic search using the detected skills.
5. Relevant portfolio links are retrieved.
6. The LLM generates a personalized professional cold email.
7. The user can view and download the generated email.

## 📁 Project Structure

```text
COLD_EMAIL_GENERATOR/
├── app/
│   ├── resource/
│   │   └── my_portfolio.csv
│   ├── chains.py
│   ├── main.py
│   ├── portfolio.py
│   └── utils.py
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd COLD_EMAIL_GENERATOR
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the `app` folder:

```text
GROQ_API_KEY=your_groq_api_key
```

Run the application:

```bash
python -m streamlit run app/main.py
```

## 📸 Screenshots

### Application Interface

![PitchPilot AI Interface](screenshots/app_interface.png)

### Job Intelligence

![Job Intelligence](screenshots/job_intelligence.png)

### Generated Email

![Generated Email](screenshots/generated_email.png)

## 🔐 Security

API keys and environment variables are excluded from the repository using `.gitignore`.

## 📌 Note

The portfolio dataset currently contains sample links for demonstration purposes. The main focus of this project is demonstrating the complete AI pipeline, including web scraping, structured information extraction, semantic retrieval, and personalized email generation.

## 👤 Author

Built by Venkata Siri