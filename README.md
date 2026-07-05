# AI Data Analysis Agent

An AI-powered data analysis agent built with Python, Pandas, and OpenAI API.

This project reads CSV data, performs statistical analysis, and uses a large language model (LLM) to generate human-readable insights.

---

## 🚀 Features

- Load and process CSV datasets
- Perform statistical analysis using Pandas
- Generate AI-powered insights using OpenAI API
- Clean and simple Python project structure
- Easy to extend and modify

---

## 🧠 Tech Stack

- Python
- Pandas
- OpenAI API
- python-dotenv

---

## 📂 Project Structure

```
data-analysis-agent/
│
├── app.py              # Main entry point
├── data/               # CSV dataset folder
├── .env                # API key (NOT uploaded to GitHub)
├── requirements.txt    # Dependencies
├── .gitignore          # Git ignored files
└── README.md
```

---

## ▶️ How to Run

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the project
```bash
python app.py
```

---

## 📊 Output Example

The program will:

- Load dataset
- Compute statistical summary
- Send structured data to OpenAI API
- Return AI-generated natural language insights

---

## 🔒 Security

API keys are stored in a `.env` file and are NOT pushed to GitHub.

Example `.env` format:

```
OPENAI_API_KEY=your_api_key_here
```

---

## 📌 Future Improvements

- Add interactive user input (chat-style agent)
- Add data visualization (matplotlib / seaborn)
- Build web interface (Streamlit)
- Support multiple datasets and file upload
- Improve prompt design for better AI responses

---

## 📈 Goal

This project demonstrates the combination of:

- Data analysis (Pandas)
- AI reasoning (OpenAI API)
- Software engineering structure (modular Python project)

into a simple but scalable AI agent system.

---

## ⚠️ Disclaimer

This project is for educational and demonstration purposes only.