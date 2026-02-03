# Hello Antigravity

A simple Python application to demonstrate the capabilities of the Antigravity agent.

## Description

This project contains a simple Python script `hello.py` that checks for a greeting function and prints a welcome message. It also includes a unit test suite in `test_hello.py` to verify the functionality.

## Getting Started

### Prerequisites

- Python 3.x
- `uv` (optional, for faster dependency management)

### Setup

1.  Create a virtual environment:
    ```bash
    uv venv
    # OR
    python -m venv .venv
    ```

2.  Activate the virtual environment:
    - Windows: `.venv\Scripts\activate`
    - Mac/Linux: `source .venv/bin/activate`

3.  Install dependencies:
    ```bash
    uv pip install gradio
    # OR
    pip install gradio
    ```

### Running the Application

To run the application, execute the following command in your terminal:

```bash
python hello.py
```

### Running Tests

To run the unit tests, use the following command:

```bash
python -m unittest test_hello.py
```

### Running Gradio App

To run the Gradio web interface:

```bash
pip install gradio
python app.py
```

To run Gradio tests:
```bash
python -m unittest test_app.py
```
