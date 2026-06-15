# 🃏 AI Flashcard Maker
 
Paste any study material and instantly generate an interactive flashcard deck powered by Claude. Built with Python + Flask.
 
![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Flask](https://img.shields.io/badge/Flask-3.0-lightgrey) ![Claude](https://img.shields.io/badge/Powered%20by-Claude-orange)
 
## Features
 
- Paste notes, textbook excerpts, articles — anything
- Choose how many cards to generate (5–20)
- Interactive flip cards with smooth 3D animation
- Memory hints on the back of each card
- "Show all cards" grid view for quick review
- Progress bar as you study through the deck
## Demo
 
![screenshot placeholder](https://via.placeholder.com/700x400?text=Add+a+screenshot+here)
 
## Getting Started
 
### 1. Clone the repo
 
```bash
git clone https://github.com/YOUR_USERNAME/ai-flashcard-maker.git
cd ai-flashcard-maker
```
 
### 2. Create a virtual environment
 
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```
 
### 3. Install dependencies
 
```bash
pip install -r requirements.txt
```
 
### 4. Set your API key
 
```bash
cp .env.example .env
```
 
Edit `.env` and add your [Anthropic API key](https://console.anthropic.com/):
 
```
ANTHROPIC_API_KEY=your_api_key_here
```
 
### 5. Run the app
 
```bash
python app.py
```
 
Open [http://localhost:5000](http://localhost:5000) in your browser.
 
## Project Structure
 
```
ai-flashcard-maker/
├── app.py              # Flask backend + Claude API call
├── templates/
│   └── index.html      # Frontend UI with card flip logic
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
 
## How It Works
 
1. User pastes text and picks a card count
2. Flask sends a structured prompt to the Claude API
3. Claude returns a JSON array of `{ front, back, hint }` cards
4. The frontend renders an interactive flip-card study deck
## License
 
MIT
