# AI Research Agent

An AI-powered research application built
using CrewAI, Groq and Streamlit.

## Features

- Single AI Research Agent
- Live Web Search
- GPT-OSS 120B
- Multiple Research Queries
- Standard and Deep Research
- Source References
- Multilingual Reports
- Markdown Report Download
- Error Handling

## Technology Stack

- Python 3.11
- CrewAI
- Groq
- Streamlit
- DDGS

## Model

openai/gpt-oss-120b

## Project Structure

- app.py
- research_agent.py
- requirements.txt
- README.md

## Deployment

1. Upload the project to GitHub.
2. Open Streamlit Community Cloud.
3. Create a new application.
4. Select app.py as the entry point.
5. Select Python 3.11.
6. Add the Groq API key in Secrets.
7. Deploy the application.

## Streamlit Secrets

GROQ_API_KEY = "your_groq_api_key"

## How to Use

1. Enter a research topic.
2. Select research depth.
3. Select report language.
4. Click Start Research.
5. Download the generated report.

## Disclaimer

AI-generated reports may contain errors.
Verify important claims using the sources.
