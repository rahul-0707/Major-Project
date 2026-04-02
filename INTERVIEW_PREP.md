# 🧠 AI-Powered Mental Health Check-in - Interview Prep Guide

This guide is derived directly from your **Project Topic Proposal** and is designed to help you ace your interviews by strictly discussing the actual scope, technologies, and objectives of your Major Project.

## 1. The "Elevator Pitch" (Tell me about your project)

**The Formula:** Problem + Solution + Tech Stack + Impact.

> "My major project, the **AI-Powered Mental Health Check-in**, addresses the increasing feelings of isolation and stress in the modern digital landscape. I noticed a lack of private, non-judgmental spaces for self-reflection. To solve this, I built a web application where users can journal their thoughts. 
> 
> The application uses **React** for the frontend, **Flask and SQLite** for the backend, and leverages **NLP libraries like TextBlob/Hugging Face** to analyze the journal entries. It provides users with a simple, high-level sentiment report and visualizes their emotional trends over time, serving as a practical tool to promote self-awareness and better mental health management."

---

## 2. Technical Architecture & Tech Stack Justification

Interviewers will ask *why* you chose these specific technologies.

### **Frontend: React (with HTML, CSS, JS)**
* **Why React?** React is excellent for building dynamic Single Page Applications (SPAs). Since the project features a text editor and a dashboard that visualizes sentiment trends, React's component-based architecture makes it easy to update the UI (like charts and journal views) without reloading the page.

### **Backend: Python & Flask**
* **Why Flask?** Flask is a micro-framework that is lightweight, simple, and perfect for small-to-medium APIs. Since the core backend task is simply to receive text, pass it to an ML model, and save it to a database, a heavy framework like Django would be overkill.
* **Why SQLite?** SQLite is self-contained and zero-configuration. For a journaling application focused on a secure, single-user or small-scale setup, it provides a fast and reliable relational database without the overhead of maintaining a separate database server.

### **AI & Machine Learning: TextBlob / Hugging Face**
* **Why these libraries?** Instead of training a model from scratch (which requires massive datasets and compute power), using pre-trained Natural Language Processing (NLP) models guarantees high accuracy for sentiment analysis (Positive, Negative, Neutral). **TextBlob** is great for fast, rule-based operations, while **Hugging Face** provides access to state-of-the-art transformer models for deeper emotional context.

---

## 3. Anticipated Interview Questions & Suggested Answers

### **Q1. Walk me through the data flow of your application. What happens when a user submits a journal entry?**
**Your Answer:** 
> "When a user logs in and submits a journal entry via the **React frontend**, the data is sent securely via an API request to the **Flask backend**. The backend first routes the text to our NLP module (using TextBlob or a Hugging Face model), which processes the text and calculates a sentiment score (Positive, Negative, or Neutral). Then, Flask saves the original entry, the timestamp, and the sentiment score into the **SQLite database**. Finally, the response is sent back to React, which updates the user's data visualization dashboard to reflect the new entry."

### **Q2. How do you handle data privacy? Journal entries are highly sensitive.**
**Your Answer:**
> "Privacy is the core of this project. First, access is protected by a secure login system. Secondly, since we use SQLite locally (or a privately hosted database) and do inferences using an on-server Python ML script, the journal text isn't being sent to third-party APIs (like OpenAI) that might use the data for training. The user's thoughts remain completely private within the application's secure perimeter."

### **Q3. I see you listed Agile/Scrum in your methodologies. How did you apply Agile to a solo/academic project?**
**Your Answer:**
> "I treated the development process as a series of iterative sprints. Instead of trying to build the entire app at once, I broke it down: 
> * **Sprint 1:** Basic UI and database schema (Login & Journal UI).
> * **Sprint 2:** Flask Backend integration and text saving.
> * **Sprint 3:** Integrating the AI model for Sentiment Analysis.
> * **Sprint 4:** Building the Data Visualization dashboard. 
> This allowed me to have a working 'Minimum Viable Product' early on and continuously verify that each feature worked."

### **Q4. What is the difference between positive/negative sentiment analysis and actual mental health diagnosis?**
**Your Answer:**
> "This is a very important distinction. The app performs **Sentiment Analysis**, not a medical diagnosis. It identifies the tone of the words used—for example, recognizing if an entry contains words associated with frustration or happiness. It is designed to encourage self-awareness and reflection for the user, not to prescribe medical advice or diagnose clinical depression."

### **Q5. If you had 6 more months to expand this, what features would you add? (Future Scope)**
**Your Answer:**
> "Right now, it detects positive, negative, or neutral sentiment. 
> 1. With more time, I would expand the NLP model to detect **specific emotions** (joy, anger, sadness, fear).
> 2. I would implement an **export feature**, allowing users to download their journal trends as a PDF to share with a real therapist if they choose to.
> 3. I would add **prompting**, where if the AI detects a string of highly negative days, it gently suggests taking a walk or doing a breathing exercise."

---

## 4. Key Concepts to Brush Up On
Make sure you understand these before the interview:
* **React:** `useState`, `useEffect`, and how you pass props to your charting library.
* **REST APIs:** How `GET` (fetch dashboard data) and `POST` (submit journal entry) work in Flask.
* **Primary vs Foreign Keys in SQL:** How your `Users` table ties to your `JournalEntries` table in SQLite.
* **Basic NLP:** Be able to explain how sentiment analysis assigns a "polarity" score to words.
