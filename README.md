# LLM Comparison

A web application to compare responses from different Large Language Models (OpenAI, Claude, and Gemini).

## Features

- Compare responses from multiple LLM providers simultaneously
- Clean, modern UI
- Real-time streaming responses
- Side-by-side comparison view

## Setup

1. Clone this repository
2. Install backend dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the backend directory with your API keys:
   ```
   OPENAI_API_KEY=your_openai_key
   CLAUDE_API_KEY=your_claude_key
   GEMINI_API_KEY=your_gemini_key
   ```

4. Run the backend server:
   ```bash
   python main.py
   ```

5. Open `frontend/index.html` in your browser

## Technologies

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript
- **LLM APIs**: OpenAI, Anthropic Claude, Google Gemini
