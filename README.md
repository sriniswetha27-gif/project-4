# Intelligent Code Reviewer & Explainer

A developer utility tool that analyzes a raw code file, identifies bugs, explains the code in plain language, and returns optimized code with Markdown syntax highlighting.

This project demonstrates:

- Code-as-context management
- Raw file ingestion for `.py`, `.js`, and `.java`
- Strict system formatting instructions
- Structured AI output with bug report, explanation, and optimized code
- Markdown rendering with syntax-highlighted code blocks

## Project Structure

```text
Project-4/
├── app.py
├── code_reviewer.py
├── sample_buggy_code.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```bash
copy .env.example .env
```

4. Add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

## Run the Web App

```bash
streamlit run app.py
```

Upload a `.py`, `.js`, or `.java` file, then click **Review code**.

## Run from the Terminal

```bash
python code_reviewer.py sample_buggy_code.py
```

You can also review your own files:

```bash
python code_reviewer.py path\to\your_file.py
```

## Output Format

The model is instructed to return:

1. Bug Report
2. Plain-Language Explanation
3. Optimized Code
4. Improvement Notes

The optimized code is returned inside a fenced Markdown code block so it displays with syntax highlighting.

## Notes

- `.env` is ignored by Git so your API key stays private.
- Supported file types are `.py`, `.js`, and `.java`.
- The raw file is passed to the model as a string variable for code-as-context analysis.
