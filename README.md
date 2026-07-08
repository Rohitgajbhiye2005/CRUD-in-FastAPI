Markdown
# FastAPI Book CRUD API

A lightweight, high-performance REST API for managing a book collection, built with Python and FastAPI. This project demonstrates structured data validation using Pydantic, proper HTTP error handling, and robust endpoint routing.

## Features

- **Get All Books**: Retrieve the complete list of available books.
- **Get Book by ID**: Fetch specific book details with fallback error handling.
- **Create Book**: Add new books with full structural validation.
- **Partial Update (PATCH)**: Safely update individual book fields dynamically.
- **Delete Book**: Remove a book from the collection by its unique ID.

---

## Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Data Validation**: [Pydantic v2](https://docs.pydantic.dev/)
- **ASGI Server**: [Uvicorn](https://www.uvicorn.org/)

---

## Getting Started

### 1. Prerequisites
Make sure you have Python 3.10+ installed on your system.

### 2. Clone and Setup
Clone the repository to your local machine and navigate into the directory:

```bash
git clone <your-github-repo-url>
cd CRUD-in-FastAPI
3. Create a Virtual Environment
It is highly recommended to isolate your dependencies using a virtual environment:

Bash
python3 -m venv .venv
source .venv/bin/activate
4. Install Dependencies
Install all required packages from the requirements.txt file:

Bash
pip install -r requirements.txt
5. Run the Application
Start the Uvicorn development server with auto-reload enabled:

Bash
uvicorn main:app --reload
The API will now be accessible locally at: http://127.0.0.1:8000

API Documentation & Testing
One of FastAPI's best features is its built-in interactive documentation. Once the server is running, open your browser and navigate to:

Swagger UI Docs: http://127.0.0.1:8000/docs – Best for visually exploring and testing the API endpoints directly from your browser.

ReDoc: http://127.0.0.1:8000/redoc – A clean, organized alternative documentation layout.

Alternatively, you can test these routes using external tools like Restfox.

Project Structure
Plaintext
├── main.py             # Main application entry point & route definitions
├── requirements.txt    # Application dependencies
├── .gitignore          # System and configuration files excluded from Git
└── README.md           # Project overview and guide
