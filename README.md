# AI Research Assistant

An AI-powered Research Assistant built with Flask and Agno, using Groq (Llama-3.3-70b-versatile) to generate detailed, structured research reports.

## Features
- Interactive Web Interface
- Detailed Research Outline: Introduction, History/Background, Key Concepts, Advantages, Disadvantages, Applications, Future Scope, and Conclusion
- Fast responses powered by Groq Llama-3.3

## Tech Stack
- **Backend**: Flask (Python)
- **AI Framework**: Agno
- **Model**: Groq (llama-3.3-70b-versatile)
- **Frontend**: Vanilla HTML / CSS / JavaScript

## Setup & Running Locally

1. **Clone the repository**:
   ```bash
   git clone https://github.com/MeghaMane18/AI_Research_Agent.git
   cd AI_Research_Agent
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**:
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your web browser.
