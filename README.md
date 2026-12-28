# AI Code Generator CLI

A simple command-line tool that generates code snippets from natural language descriptions using OpenAI API.

## Features
- Generate Python code from natural language prompts
- Specify language (Python, JavaScript, etc.)
- Save generated code to files
- Syntax highlighting in terminal output

## Installation
```bash
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python gen_code.py "Write a function that calculates factorial recursively" --lang python --output factorial.py
```

The code is saved to the specified file path.

## Important Notes
- This tool **simulates the OpenAI API** during testing; no real credits are spent during tests.
- In production, set the `OPENAI_API_KEY` environment variable with your API key.
- Example: `export OPENAI_API_KEY="sk-..."` (Linux/macOS) or `set OPENAI_API_KEY=sk-...` (Windows).

## License
MIT License