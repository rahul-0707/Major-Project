# Project Roadmap: AI-Powered Mental Health Check-in

This roadmap is structured using the **Agile/Scrum** methodology described in the project proposal. The project is divided into iterative sprints to ensure a functional Minimum Viable Product (MVP) is achieved early and refined continuously.

## Sprint 1: Project Setup, Basic UI, and Database Configuration
- [ ] Initialize repository and folder structure (`backend/` and `frontend/`)
- [ ] Set up Python virtual environment and install Flask/SQLite dependencies
- [ ] Initialize React frontend application (`npx create-react-app frontend` or Vite)
- [ ] Design the SQLite Database Schema (Users table, JournalEntries table)
- [ ] Build the basic React User Interface (Login Screen, Text Editor layout)

## Sprint 2: Backend API & Data Persistence
- [ ] Develop Flask API RESTful endpoints (GET/POST)
- [ ] Implement user authentication route (mock/simple login initially)
- [ ] Create the `/api/journal` POST route to receive text from the React frontend
- [ ] Connect Flask to SQLite to securely INSERT new journal entries
- [ ] Make a GET route to retrieve past journal entries for the logged-in user

## Sprint 3: AI & Sentiment Analysis Integration
- [ ] Install NLP library (TextBlob or Hugging Face Transformers)
- [ ] Create Python utility scripts in `ai_models/` to process journal text
- [ ] Integrate sentiment analysis into the Flask POST route (evaluate before saving entry)
- [ ] Update SQLite schema (if necessary) to ensure `sentiment_score` is stored along with text
- [ ] Test the backend processing to ensure it returns Positive/Negative/Neutral correctly

## Sprint 4: Data Visualization Dashboard (React)
- [ ] Install a frontend charting library in React (e.g., Chart.js or Recharts)
- [ ] Create a Dashboard component in React
- [ ] Fetch the user's historical journal entries and sentiment scores via the Flask GET route
- [ ] Render a time-series chart showing sentiment trends over time
- [ ] Add basic UI feedback (toast notifications on successful journal submit)

## Sprint 5: Testing, Polish & Documentation
- [ ] Perform Unit testing on Flask API routes
- [ ] Validate Sentiment Analysis accuracy with sample journal texts
- [ ] Perform UI testing to ensure responsiveness across desktop and mobile views
- [ ] Write detailed code comments and finalize the Project Report
- [ ] Prepare deployment materials (if hosting is required)

---

> **Note:** Development strictly follows the *AI-Powered Mental Health Check-in* PDF guidelines, maintaining focus on journaling and privacy using Flask, React, SQLite, and NLP.
