# Simple Website Chatbot

A Python-based virtual assistant that scrapes the [Phoenix Digital Technologies](https://phoenixdigitaltech.net/) website and answers user questions based on the extracted content. 

This project was built to demonstrate basic web scraping and natural language keyword matching without relying on heavy external LLMs or frameworks. It runs entirely in the console.

## Features
- **Web Scraping:** Automatically fetches and extracts headings and paragraph text from the target website using `requests` and `BeautifulSoup`.
- **Local Knowledge Base:** Stores the extracted content locally in a text file (`knowledge_base.txt`) to avoid repeated network requests.
- **Keyword Matching:** Implements a custom stop-word filter and keyword matcher to find the most relevant answers to user queries.
- **Console Interface:** A simple, interactive command-line interface for the user to chat with the bot.

## Prerequisites
To run this application on any system, you will need:
- [Python 3.7 or higher](https://www.python.org/downloads/) installed.
- Internet connection (for the initial scraping phase).

## Setup & Installation

1. **Clone the repository** (or download the ZIP file):
   ```bash
   git clone https://github.com/YOUR_ACTUAL_GITHUB_USERNAME/simple-website-chatbot.git
   cd simple-website-chatbot
   ```

2. **(Optional but recommended) Create a virtual environment:**
   ```bash
   python -m venv .venv
   
   # Windows:
   .\.venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application:**
   ```bash
   python main.py
   ```

2. On the **first run**, the bot will display a "Fetching website content..." message as it scrapes the website and builds the `knowledge_base.txt` file.

3. **Ask questions!** Here are some example questions you can try based on the assignment:
   - *What services does the company provide?*
   - *Does the company provide cloud solutions?*
   - *What is AI/ML service?*
   - *What security solutions are available?*

4. Type `exit` or `quit` to end the session.

## Project Structure
- `main.py`: The entry point of the application containing the console loop.
- `scraper.py`: Contains the logic to fetch and parse the website HTML.
- `chatbot.py`: Contains the NLP logic, stop-words list, and text-matching algorithm.
- `requirements.txt`: Python package dependencies.
- `knowledge_base.txt`: Generated automatically. Stores the parsed website text.