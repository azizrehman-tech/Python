# Python Learning Projects

A collection of Python exercises, study notes, and small applications covering core language concepts and practical projects. Most files are intended to be run independently; this repository is not a single packaged application.

## What’s inside

| Directory or file | Topics and examples |
| --- | --- |
| `Basic_python.py`, `conditional`, `loops`, `Data_types`, `Functions`, `comprehension` | Python fundamentals, control flow, collections, functions, and comprehensions |
| `Python_Revision`, `python_foudation`, `opps`, `Decorator`, `Generator`, `pydantic` | Revision exercises and object-oriented, decorator, generator, and data-modeling examples |
| `File_handling`, `Automation`, `Utilities_`, `multithreading`, `Asyncrios_P` | Files, automation, utilities, concurrency, and asynchronous programming |
| `DSAWork.py` | Data-structure and algorithm examples |
| `Web_Scaping` | Web-scraping exercises using Python libraries |
| `data_science` | Data-analysis exercises, notebooks, and sample data |
| `chai_bussiness` | A small package/import exercise and an AI tutor example |
| `shortner_Url` | A Flask URL shortener with SQLite storage, analytics, QR codes, and CSV export |
| `openAI_project` | Experimental resume-parsing and function-calling examples |

The repository also contains sample datasets, notebooks, images, and local SQLite databases used by individual exercises.

## Getting started

Install Python, then open a terminal in the repository root. Create and activate a virtual environment using PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

There is no root-level dependency file. Standard-library exercises can usually be run directly. For a project that uses third-party packages, install only that project's dependencies; for example, the URL shortener uses Flask and `qrcode`:

```powershell
python -m pip install Flask "qrcode[pil]"
```

Some directories include their own requirements file. Check the relevant script and requirements file before installing packages, since dependencies are not shared across the repository.

## Run an example

Run commands from the repository root. For example:

```powershell
python DSAWork.py
python Automation\day_1.py
python shortner_Url\app.py
```

The URL shortener is available at [http://localhost:8000](http://localhost:8000) after it starts. It creates or updates its SQLite database in `shortner_Url`. Keep this development server local; do not expose it to an untrusted network.

Individual scripts may prompt for input, use relative file paths, or depend on local data. Run them from the directory and with the inputs expected by that exercise.

## External services and credentials

Some AI examples call external model APIs and require provider-specific packages and credentials. The OpenAI examples use `OPENAI_API_KEY`; the Gemini tutor example uses `GEMINI_API_KEY`. Set the required variable in your environment before running an example, never commit API keys, and review an example before running it. Do not use real personal or confidential data in sample workflows unless the service and its data-handling terms are appropriate.

## Notes

- Exercises are organized by topic and may represent different stages of learning.
- Not every script is a production-ready application, and there is no repository-wide test suite or common entry point.
- `database.db`, CSV/JSON files, and other sample assets may be read or changed by individual programs. Back up any data you want to keep before running an exercise that writes files.
