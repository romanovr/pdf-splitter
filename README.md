# PDF Splitter (2-page chunks)

Desktop Python tool for splitting PDF files into chunks of 2 pages using a PySide6 GUI and `pypdf` core logic.

## Features

- Select a source PDF file
- Choose an output directory
- Split into files containing 2 pages each (`chunk_001.pdf`, `chunk_002.pdf`, ...)
- Works even when the total page count is odd (last chunk will contain 1 page)

## Requirements

- Python 3.10+
- Dependencies from `requirements.txt`

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m src.pdf_splitter_app
```

## Project layout

```text
pdf-splitter/
  src/
    pdf_splitter_app/
      __init__.py
      __main__.py
      core.py
      gui.py
  requirements.txt
  .gitignore
  README.md
```
