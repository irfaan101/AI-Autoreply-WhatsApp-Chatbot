# AI Autoreply WhatsApp Chatbot

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Automation-45ba4b?logo=playwright)](https://playwright.dev/)
[![Groq](https://img.shields.io/badge/AI-Groq-orange)](https://groq.com/)
[![WhatsApp Web](https://img.shields.io/badge/WhatsApp-Web-25D366?logo=whatsapp)](https://web.whatsapp.com/)
[![MIT License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An AI-powered WhatsApp auto-reply chatbot built with Python, Playwright, and Groq.

The chatbot reads recent WhatsApp conversation history, understands the latest incoming message using an AI model, generates a short natural reply based on a configurable personal profile, and sends the reply automatically through WhatsApp Web.

> ⚠️ This project is intended for educational and personal automation purposes. Use it responsibly and follow WhatsApp's terms and applicable policies.

---

## ✨ Features

- 🤖 AI-generated WhatsApp replies using Groq
- 💬 Reads recent WhatsApp conversation context
- 🧠 Uses conversation history to understand contextual messages
- 👤 Configurable personal profile
- 🎓 Separate education information
- 💼 Separate professional information
- 🔐 Keeps private profile data outside Git
- 🌐 Automates WhatsApp Web using Playwright
- 📩 Automatically detects new incoming messages
- 🚫 Ignores messages sent by the account owner
- 🚫 Ignores messages from unknown senders
- 🇮🇳 Natural Hindi / Hinglish / English replies
- 😊 Occasional context-based emoji usage
- ⚡ Short and natural replies
- 🛡️ Reduces hallucination of personal information
- 🛑 Supports stopping the bot with `Ctrl + C`

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Groq API | AI response generation |
| Llama 3.1 8B Instant | AI language model |
| Playwright | WhatsApp Web browser automation |
| python-dotenv | Environment variable management |
| JSON | Profile and configuration data |
| WhatsApp Web | Messaging interface |

---

## 📁 Project Structure

```text
AI-Autoreply-WhatsApp-Chatbot/
│
├── main.py
├── ai_reply.py
├── whatsapp_reader.py
│
├── profile.example.json
├── education.example.json
├── professional.example.json
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Private Files

The following files are intentionally excluded from GitHub:

```text
.env
profile.json
education.json
professional.json
venv/
whatsapp_session/
__pycache__/
```

These files may contain API credentials, personal information, local browser session data, or Python environment files.

---

# 🚀 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/irfaan101/AI-Autoreply-WhatsApp-Chatbot.git
```

Go inside the project:

```bash
cd AI-Autoreply-WhatsApp-Chatbot
```

---

## 2. Create a Virtual Environment

### Windows

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

You should see:

```text
(venv)
```

before your PowerShell prompt.

---

## 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

---

## 4. Install Playwright Chromium

The project uses Playwright to control WhatsApp Web.

Run:

```powershell
python -m playwright install chromium
```

---

# 🔑 Groq API Setup

The chatbot requires a Groq API key.

Create a `.env` file in the project root.

Example:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Do **not** upload the real `.env` file to GitHub.

The repository contains:

```text
.env.example
```

as a safe template.

---

# 👤 Personal Profile Setup

The chatbot uses separate JSON files for personal information.

Create these files locally:

```text
profile.json
education.json
professional.json
```

The repository provides safe templates:

```text
profile.example.json
education.example.json
professional.example.json
```

Copy the example files and rename them:

```text
profile.example.json       → profile.json
education.example.json     → education.json
professional.example.json  → professional.json
```

Then add your own information locally.

### Important

Do not upload these private files to GitHub.

They are already included in `.gitignore`.

---

# ▶️ Run the Bot

Start the application with:

```powershell
python main.py
```

The program will open WhatsApp Web.

You may need to scan the QR code the first time.

After WhatsApp Web is ready, the program asks you to open the friend's chat.

Example:

```text
WhatsApp Web opened.
If needed, scan the QR code once.

Press ENTER after WhatsApp is ready...

WhatsApp is ready.
Open the friend's chat.

Press ENTER after opening the chat...
```

After opening the desired chat, press `ENTER`.

The bot reads the recent conversation and starts monitoring for new messages.

---

# 💬 How It Works

The application works in the following flow:

```text
WhatsApp Web
      │
      ▼
Read Recent Messages
      │
      ▼
Identify Sender
      │
      ▼
Detect New Message
      │
      ▼
Read Conversation Context
      │
      ▼
Load Personal Profile
      │
      ▼
Groq AI
      │
      ▼
Generate Natural Reply
      │
      ▼
Send Reply Through WhatsApp Web
```

---

# 🧠 AI Reply System

The AI receives:

1. Recent WhatsApp conversation
2. Latest incoming message
3. Personal profile
4. Education information
5. Professional information
6. Conversation rules
7. Privacy rules
8. Reply style instructions

The AI is instructed to:

- Understand the conversation before replying
- Answer the actual question
- Use previous messages for context
- Avoid inventing personal information
- Keep replies short
- Match the friend's language
- Match the conversation tone
- Avoid unnecessary explanations
- Use emojis only when appropriate

---

# 😊 Reply Style

The chatbot supports:

```text
Hindi
Hinglish
English
```

It tries to match the language and style used by the other person.

### Example 1

```text
Friend:
Kaha hai?

Bot:
Library me hu.
```

### Example 2

```text
Friend:
Bhai kya scene hai 😂

Bot:
Kuch nahi bhai, bas chill kar raha hu 😂
```

Emojis are optional and are not added to every message.

---

# 🔐 Privacy & Security

Privacy is an important part of this project.

The following information should remain local:

```text
.env
profile.json
education.json
professional.json
whatsapp_session/
venv/
```

### API Key

Never share your Groq API key publicly.

Never commit:

```text
.env
```

to GitHub.

### Personal Information

Do not upload private information such as:

- Phone numbers
- Passwords
- OTPs
- Bank information
- UPI information
- Private documents
- Enrollment numbers
- Roll numbers
- Exact personal addresses
- Other confidential information

---

# 🛡️ AI Safety Rules

The chatbot is designed not to automatically make important decisions on behalf of the user.

For example, it should not automatically agree to:

- Send money
- Send documents
- Send a resume
- Accept a job
- Reject a job
- Travel somewhere
- Meet someone
- Make a call
- Share confidential information
- Make promises
- Make commitments

unless the conversation clearly establishes that the user has already agreed.

---

# 🚫 Message Handling

The bot does not reply to its own messages.

Example:

```text
Irfaan: Hello
```

The bot detects that the message was sent by Irfaan and skips it.

It also skips messages where the sender cannot be identified.

---

# ⚙️ Configuration

The main AI configuration is located in:

```text
ai_reply.py
```

WhatsApp Web reading and browser management are handled by:

```text
whatsapp_reader.py
```

The main automation loop is handled by:

```text
main.py
```

---

# 📦 Dependencies

The main dependencies are:

```text
groq
playwright
python-dotenv
```

Install them using:

```powershell
python -m pip install -r requirements.txt
```

---

# 🌐 WhatsApp Session

The project uses a persistent Playwright browser session:

```text
whatsapp_session/
```

This allows the WhatsApp Web login/session data to remain available locally.

The session directory is intentionally ignored by Git.

Do not upload it to GitHub.

---

# 🛑 Stop the Bot

To stop the chatbot:

```text
Ctrl + C
```

The program will stop monitoring and close the browser.

---

# ⚠️ Limitations

This is a personal automation project and has some limitations:

- WhatsApp Web UI changes may break Playwright selectors.
- AI-generated replies may occasionally be incorrect.
- AI may misunderstand ambiguous messages.
- Internet connection is required.
- Groq API limits apply.
- WhatsApp Web must be accessible.
- The chatbot should be monitored when used for real conversations.
- The project is not intended to replace human judgment.

---

# 🧪 Example

A conversation might look like:

```text
Friend:
Sun bhai

AI:
Haan bol

Friend:
Kaha hai?

AI:
Library me hu
```

The chatbot uses the previous conversation to understand the context instead of treating every message as an isolated sentence.

---

# 📌 Project Status

```text
Status: Working
Version: Initial Release
```

Current implementation includes:

- WhatsApp Web automation
- Recent chat reading
- New message detection
- AI reply generation
- Automatic message sending
- Personal profile support
- Privacy protection through `.gitignore`
- Groq API integration

---

# 👨‍💻 Author

**Irfaan Mansoori**

Computer Science & Engineering

GitHub:

https://github.com/irfaan101

LinkedIn:

https://www.linkedin.com/in/irfaan-sta/

---

# 📄 License

This project is licensed under the MIT License.

You are free to use, copy, modify, merge, publish, distribute, sublicense, and sell copies of this software, subject to the terms of the license.

See the [LICENSE](LICENSE) file for the full license text.