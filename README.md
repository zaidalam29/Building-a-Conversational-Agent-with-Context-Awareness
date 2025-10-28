# 🤖 LangChain Conversational AI Chatbot (Flask + OpenAI)

This is a **fully dynamic conversational AI chatbot** built using **Flask, LangChain, and OpenAI**.  
It includes a beautiful **frontend UI** for real-time conversation.

Developed by **Zaid Alam – Full Stack Developer** 🧑‍💻

---

## 🚀 Features

✅ Dynamic chat interface (frontend in HTML + JS)  
✅ Memory-based chat (context-aware conversation)  
✅ Secure API key loading via `.env`  
✅ LangChain integrated with `ChatOpenAI`  
✅ Clean UI built with Flask templates  
✅ Error handling for all edge cases  

---

## 🧱 Folder Structure

```
chatbot-app/
│
├── app.py
├── .env
├── requirements.txt
└── templates/
    └── index.html
```

---

## ⚙️ 1️⃣ Installation Guide

### Step 1 — Clone the Repository
```bash
git clone https://github.com/<your-username>/chatbot-app.git
cd chatbot-app
```

### Step 2 — Create a Virtual Environment (Recommended)
```bash
python -m venv venv
```

Activate the environment:

**For Windows:**
```bash
venv\Scripts\activate
```

**For macOS/Linux:**
```bash
source venv/bin/activate
```

---

## 📦 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If `pip` command is not recognized, try:
```bash
python -m pip install -r requirements.txt
```

---

## 🔑 3️⃣ Setup Environment Variables

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_openai_api_key_here
```

> 🧠 Get your API key from [https://platform.openai.com/account/api-keys](https://platform.openai.com/account/api-keys)

---

## 🧠 4️⃣ Run the Flask App

```bash
python app.py
```

If everything is fine, Flask will start at:
```
http://127.0.0.1:5000
```

---

## 💬 5️⃣ Frontend Chat UI

Open your browser and visit:
```
http://127.0.0.1:5000
```

You’ll see a clean, dynamic chat interface:
- Type a message and press **Send**
- Get AI responses in real time
- Chat history is maintained per session

---

## ⚠️ Common Errors

| Error | Meaning | Solution |
|-------|----------|-----------|
| `ValueError: OPENAI_API_KEY not found` | `.env` file missing or invalid key | Add correct key in `.env` |
| `ModuleNotFoundError` | Missing dependencies | Run `pip install -r requirements.txt` |
| `500 Internal Server Error` | OpenAI API issue | Check key validity or network connection |

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| Backend | Flask |
| AI Model | OpenAI GPT-4o-mini (via LangChain) |
| Memory | LangChain ChatMessageHistory |
| Frontend | HTML + JavaScript |
| Config | python-dotenv |

---

## 💡 Example Conversation

**You:** Hi there!  
**AI:** Hello! I'm your helpful AI assistant. How can I assist you today?  
**You:** Tell me a programming joke.  
**AI:** Why do programmers hate nature? It has too many bugs! 🐞  

---

## 👨‍💻 Developed By

**Zaid Alam**  
*Full Stack Developer*  
🌐 [zaidalam.in](https://zaidalam.in)

---

## 🧠 Future Improvements (Optional Ideas)

- 🔹 Store chat history in MongoDB / PostgreSQL  
- 🔹 Add user authentication  
- 🔹 Export chat as PDF  
- 🔹 Add voice input (speech-to-text)  
- 🔹 Deploy on AWS / Render / Vercel  

---

## 🏁 License

This project is open-source and free to use for educational or commercial purposes.  
If you use it, please give credit to **Zaid Alam – Full Stack Developer** 🙌
