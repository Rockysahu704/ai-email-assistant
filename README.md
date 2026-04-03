# 🚀 AI Email Assistant (CrewAI + Gmail API)

An AI-powered email automation system that generates emails, creates drafts, and automatically replies to incoming emails using multi-agent architecture.

---

## 📌 Features

- ✉️ Generate professional emails using AI
- 📝 Automatically create Gmail drafts
- 📥 Detect incoming email replies
- 🤖 Generate AI-powered responses
- 🔁 Save replies as drafts in the same email thread
- ⚡ Fully automated workflow using CrewAI agents

---

## 🧠 How It Works
User Input (Terminal)
↓
AI Email Generation (CrewAI)
↓
Gmail Draft Creation
↓
Incoming Email Reply
↓
AI Reply Generation
↓
Draft Reply (Threaded)


---

## 🛠️ Tech Stack

- **Python**
- **CrewAI (Multi-Agent System)**
- **Groq LLM (Llama 3.3)**
- **Gmail API (OAuth 2.0)**
- **Google Cloud Platform**

---

## 📂 Project Structure
email-crewai/
│
├── agents.py # AI agents (content, formatter, sender)
├── tasks.py # Task definitions for CrewAI
├── email_sender.py # Gmail API integration
├── auto_reply.py # Auto-reply logic
├── auto_reply_runner.py # Background runner
├── main.py # Manual email generation
├── credentials.json # Google OAuth (ignored)
├── token.json # Auth token (ignored)
└── requirements.txt


---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
git clone https://github.com/Rockysahu704/ai-email-assistant.git

cd ai-email-assistant

---

### 2️⃣ Create Virtual Environment

---

### 3️⃣ Install Dependencies
pip install -r requirements.txt


---

### 4️⃣ Setup Gmail API

- Go to Google Cloud Console
- Enable **Gmail API**
- Create OAuth credentials
- Download `credentials.json`
- Place it inside project folder

---

### 5️⃣ Run Project

#### 👉 Generate Email (Manual)
python main.py


#### 👉 Run Auto Reply System

#### 👉 Run Auto Reply System
python auto_reply_runner.py


---

## 🔐 Environment Variables

Create `.env` file:
GROQ_API_KEY=your_groq_api_key


---

## ⚠️ Important Notes

- Do NOT upload `credentials.json` and `token.json` to GitHub
- Always delete `token.json` when changing Gmail scopes
- Gmail API requires proper OAuth permissions

---

## 🎯 Use Cases

- Automated email assistants
- Customer support automation
- Productivity tools
- AI workflow automation

---

## 💡 Future Improvements

- Slack integration for UI
- Email preview before sending
- Send vs Draft option
- Attachment support
- Smart filtering of emails

---

## 🤝 Contributing

Feel free to fork this repo and improve it!

---

## 📬 Contact

**Rocky Sahu**  
📧 sahurocky704@gmail.com  

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!