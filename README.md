# News App with AI Summarizer

A Python command-line news application that allows users to:

- view top headlines by country and category
- search for news articles using keywords, language, and domain
- summarize selected news articles using the OpenAI API

This project uses the **NewsAPI** to fetch news data and the **OpenAI API** to generate short AI summaries.

---

## Features

### 1. Top Headlines
Users can:
- choose a news **category**
- choose a **country**
- view a list of top headlines

Each article displays:
- title
- source
- published date
- URL

### 2. Search News Articles
Users can search news articles by:
- **language**
- **domain**
- **keywords**

Each search result displays:
- title
- keywords
- source
- published date
- URL
- description

### 3. AI News Summarizer
Users can:
- choose an article number from the fetched headlines or search results
- generate a short AI summary of that article

The summarizer is designed to:
- keep the summary short and clear
- highlight the main topic
- stay neutral
- avoid adding outside information

### 4. Exit Option
Users can exit the program from the main menu.

---

## Technologies Used

- **Python**
- **requests** – for making API calls to NewsAPI
- **time** – for adding a short delay before summarizing
- **json** – for optional JSON formatting
- **OpenAI API** – for AI-generated summaries
- **NewsAPI** – for retrieving news articles

---

## Project Structure

```bash
├── NewsAPI.py
│ ├── main.py # Entry point and CLI menu
│ ├── news_api.py # Fetches news from NewsAPI
│ ├── summarizer.py # Generates AI summaries using OpenAI
│ ├── utils.py # Helper functions
│
├── data/
│ └── sample_output.json # Example output (optional)
│
├── .env # Environment variables (API keys)
├── .gitignore # Ignored files
├── requirements.txt # Project dependencies
└── README.md # Documentation
