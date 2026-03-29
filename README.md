# 📚 Virtual Library

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0.0-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite)

A personal book tracking web app — add, rate, edit, and remove books from your collection.

---

## Summary

Virtual Library is a CRUD web application that lets you keep track of books you've read or want to read. You can add books with their title, author, and a rating out of 10, update ratings as your opinion changes, and remove books you no longer want in your list. All data is stored locally in a SQLite database, so no external database setup is needed.

---

## Features

- 📖 View all books sorted alphabetically
- ➕ Add a book with title, author, and rating (out of 10)
- ✏️ Edit a book's rating
- 🗑️ Delete a book

---

## Tech Stack

| Layer    | Technology       |
|----------|------------------|
| Backend  | Python / Flask   |
| ORM      | Flask-SQLAlchemy |
| Database | SQLite           |

---

## Setup

1. Clone the repo and navigate to the project folder.

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python main.py
   ```

4. Open your browser at `http://127.0.0.1:5000`

---

## Project Structure

```
Virtual Library project/
├── main.py              # App entry point and routes
├── requirements.txt     # Python dependencies
├── templates/
│   ├── index.html       # Home page — lists all books
│   ├── add.html         # Add a new book
│   └── edit.html        # Edit a book's rating
└── instance/
    └── books-collection.db  # SQLite database (auto-created)
```
