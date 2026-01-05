# NFL Injury Agent

This project is a tool for extracting structured information about NFL player injuries from news articles. It uses a language model to analyze news content and identify key details about player injuries, such as the player's name, their team, the type of injury, and the date of the injury.

## How it Works

The agent performs the following steps:

1. **Fetches News:** It retrieves the latest news articles related to the NFL from a configured news source.
2. **Extracts Information:** For each article, it uses a powerful language model to read the text and extract relevant details about player injuries.
3. **Structures Data:** The extracted information is organized into a clean, structured format for easy use.

## Configuration

Before running the application, you need to set up an environment variable with your API key for the news source:

```bash
export news_data_api_key="YOUR_API_KEY"
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Replace `"YOUR_API_KEY"` with your actual API key.

## Installation

To install the necessary dependencies, run the following command:

```bash
uv sync
```

## Usage

To run the agent, execute the main script from the root directory:

```bash
uv run src/main.py
```

The script will then fetch the latest articles, process them, and print the extracted injury information to the console.

## Dependencies

- [LangChain](https://www.langchain.com/)
- [Google Gemini](https://deepmind.google/technologies/gemini/)
- [Pydantic](https://pydantic-docs.helpmanual.io/)
