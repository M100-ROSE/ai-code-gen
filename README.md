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

## Example

```bash
python gen_code.py "Create a simple React component that displays a counter" --lang javascript --output Counter.js
```

## License

MIT License