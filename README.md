# 📚 AI Assignment Solver & Auto-Submitter

An **AI-powered autonomous Android agent** that automatically finds academic assignments from WhatsApp groups, solves them using AI, and submits them to the provided submission link — **without human intervention**.

Built using **DroidRun (DEV version)**, **LLM agents**, and **real Android device automation**.

---

## 🚀 Project Overview

This project creates an **autonomous mobile AI agent** that behaves like a responsible student assistant. Once configured, the agent independently completes the full assignment workflow end-to-end.

### What the agent does

1. Unlocks the phone (if locked)
2. Opens WhatsApp
3. Searches for a specific academic WhatsApp group
4. Detects the latest assignment
5. Downloads the assignment (PDF / image / text)
6. Solves the assignment using an AI model
7. Uploads the solution
8. Submits it to the provided Google Form or submission portal

All actions are executed **on a real Android device**, not a simulator.

---

## 🧠 User Inputs

Before execution, the user provides:

* **Name**
* **Roll Number**
* **Email ID**
* **Phone lock password / PIN**
* **Academic WhatsApp group name**
* **Assignment submission link**

The agent automatically uses this information when filling forms and submitting assignments.

---

## ✨ Key Features

* 🔍 Intelligent WhatsApp group search
* 📄 Automatic assignment detection
* 🤖 AI-based assignment solving
* 📤 Auto-upload & submission
* 🔐 Phone unlock & UI navigation
* 📊 Trajectory logging for debugging
* 🧩 Modular multi-agent architecture
* ⚡ Fully asynchronous execution

---

## 🏗️ Tech Stack

* **Python 3.10+**
* **DroidRun (DEV version)**
* **LlamaIndex**
* **Google Gemini** (`llama-index-llms-google-genai`)
* **Android Debug Bridge (ADB)**
* **Async workflows (`asyncio`)**

---

## 📁 Project Structure

```
droidrun-dev-project/
│
├── agents/                  # Agent logic
├── trajectories/            # Execution logs
├── final_demo_agents.py     # Multi-agent demo
├── test_agent.py            # Main testing entry point
├── README.md
└── .env                     # API keys (not committed)
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/ai-assignment-solver.git
cd ai-assignment-solver
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install DroidRun (DEV Version)

```bash
git clone https://github.com/droidrun/droidrun.git
cd droidrun
pip install -e .
cd ..
```

### 4️⃣ Install Dependencies

```bash
pip install python-dotenv llama-index llama-index-llms-google-genai
```

### 5️⃣ Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 6️⃣ Android Device Setup

* Enable **USB Debugging**
* Install **DroidRun Portal APK**
* Enable **Accessibility permissions**
* Connect the device via USB

Run once:

```bash
python -m droidrun setup
```

---

## ▶️ Running the Project

### Single-Agent Test

```bash
python test_agent.py
```

### Multi-Agent Demo

```bash
python final_demo_agents.py
```

Execution logs are saved in the `trajectories/` directory.

---

## ⚠️ Important Notes

* Requires a **real Android device**
* Stable internet connection recommended
* WhatsApp UI changes may require prompt updates
* Android automation may vary by device model

---

## 🔒 Ethics & Disclaimer

This project is intended **strictly for educational and research purposes**.

* Do **not** misuse this system for academic dishonesty
* Always follow your institution’s rules
* The author takes **no responsibility** for misuse

---

## 🛠️ Future Improvements

* OCR support for scanned assignments
* Multiple assignment handling
* Cloud-based execution
* Admin dashboard
* Voice-based confirmation
* Multi-device orchestration

---

## 👤 Author

**Prashant Raj**
B.Tech CSE, IIT Patna
Interests: AI, Automation, Systems, Agents , coding , DSA , ML , DL

**Saubhagya Ji Jaiswal**
B.Tech ME, IIT Patna
Interests: AI, Automation, Systems, Agents, Machine Learning , DeepLearning

---

## ⭐ Final Note

> This project demonstrates how **LLM agents combined with mobile automation** can solve real-world workflow problems.

If you find this project useful, consider ⭐ starring the repository.
