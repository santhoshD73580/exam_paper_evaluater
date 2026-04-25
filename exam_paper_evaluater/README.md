# AI Exam Evaluator

An AI-powered exam evaluation tool built with Google Gemini that scores student answers and provides feedback.

## Features

- Evaluate individual student answers with AI-generated scores and feedback
- Batch evaluation for multiple questions at once
- Structured output with scores (0-100) and detailed feedback

## Setup

1. Install dependencies into the same Python interpreter you use to run the app:

```bash
py -3.13 -m pip install -r requirements.txt
```

2. Set your Gemini API key in the same terminal session:

```bash
set GEMINI_API_KEY=your_api_key_here
```

3. Optional: choose a different Gemini model:

```bash
set GEMINI_MODEL=gemini-2.0-flash
```

## Usage

Run the example:

```bash
py -3.13 app.py
```

## Notes

- If you previously ran `pip install anthropic`, that package is not used by the current code.
- If you see `ModuleNotFoundError`, make sure you installed requirements with the same Python version that runs `app.py`.
- If you see a quota error from Gemini, the API key or project has no available quota. Add billing, wait for reset, or use another key.

## Project Structure

```text
ai_exam_evaluator/
|-- app.py
|-- evaluator.py
|-- requirements.txt
`-- README.md
```
