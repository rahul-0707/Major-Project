<div align="center">

# 🧠 AI-Powered Mental Health Check-in
**A Private, Journaling-Based Sentiment Analysis Platform**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-Backend-000000?logo=flask)](https://flask.palletsprojects.com/)
[![React](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react)](https://reactjs.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)](https://sqlite.org/index.html)
[![AI: NLP](https://img.shields.io/badge/AI-NLP%20(TextBlob%2FHuggingFace)-orange)](https://huggingface.co/)

*Empowering well-being through intelligent, private self-reflection and emotional tracking.*

---

</div>

## 📖 Overview

The **AI-Powered Mental Health Check-in** is a web-based application designed to provide users with a private, non-judgmental digital space to journal their thoughts and feelings. Utilizing Artificial Intelligence and Natural Language Processing (NLP), the application analyzes journal entries to provide simple, actionable sentiment feedback. By empowering users to track their emotional trends over time, this tool encourages self-awareness and serves as a starting point for better mental health management in an increasingly stressful digital landscape.

## ✨ Key Features

- 📝 **Private Digital Journal:** A secure, intuitive text editor where users can safely log their daily thoughts.
- 🤖 **AI-Powered Sentiment Analysis:** Automatically classifies the emotional tone of entries (Positive, Negative, or Neutral) using advanced NLP models.
- 📊 **Visual Dashboard:** Beautiful, interactive charts (via React/JavaScript libraries) to visualize sentiment trends over weeks or months.
- 🔒 **Secure Authorization:** Login system ensuring complete user privacy and data separation.
- 🗄️ **Local Data Storage:** SQLite integration to ensure journals remain private and are not processed securely without third-party data tracking.

## 🏗️ Project Architecture & Tech Stack

This project strictly adheres to the approved project proposal requirements:

### **Frontend**
- **HTML, CSS, JavaScript**
- **React:** Used to build a responsive, dynamic Single Page Application (SPA), providing seamless transitions between the journal editor and the visualization dashboard.

### **Backend**
- **Python (Flask Framework):** A lightweight and efficient backend to handle API routing securely.
- **SQLite Database:** A reliable, zero-config relational database for storing user credentials and linking them to their secure journal entries.

### **AI / Machine Learning**
- **TextBlob / Hugging Face Pre-trained Models:** Used for state-of-the-art Natural Language Processing (NLP) to deduce sentiment polarity without the need to train complex models from scratch.

## 📁 Repository Structure

```text
📦 Major-Project
 ┣ 📂 backend/         # Flask API services & SQLite DB configuration
 ┣ 📂 frontend/        # React application (UI, state management, charts)
 ┣ 📂 ai_models/       # NLP Sentiment analysis scripts (TextBlob/HuggingFace wrappers)
 ┣ 📂 tests/           # Unit and integration testing
 ┣ 📜 README.md        # Project documentation
 ┗ 📜 todos.md         # Agile/Scrum sprint breakdown & tasks
```

## 🚀 Getting Started

### Prerequisites

Ensure you have the following installed to run the platform locally:
- **Python 3.9** or higher
- **Node.js & npm** (for frontend development)

### Backend Setup (Flask)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rahul-0707/Major-Project.git
   cd Major-Project
   ```

2. **Set up the virtual environment & install dependencies:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r backend/requirements.txt
   ```

3. **Run the Flask server:**
   ```bash
   python backend/app.py
   ```

### Frontend Setup (React)

1. **Navigate to the frontend folder:**
   ```bash
   cd frontend
   ```

2. **Install dependencies and start development server:**
   ```bash
   npm install
   npm start
   ```

## 🗺️ Roadmap & Agile Sprints

Development is structured using Agile/Scrum methodologies. For a detailed breakdown of sprints, milestones, and what's currently in progress, please refer to our [todos.md](./todos.md).

## 🛡️ License & Acknowledgements

- **License:** This project is licensed under the MIT License.
- **Acknowledgements:** Special thanks to Graphic Era Hill University, School of Computer Applications, and mentors for support making this project possible.

---
<div align="center">
  <i>Developed with ❤️ for better Mental Health by Rahul Singh Parihar.</i>
</div>
