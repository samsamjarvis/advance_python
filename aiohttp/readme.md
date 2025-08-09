# Simple aiohttp Authentication API

This project is a **simple web server** built with the `aiohttp` framework and SQLite database, providing user **registration** and **login** functionality.

---

## Features

- Creates SQLite database and `user` table if not exists
- User registration with unique username and password
- User login with username and password verification
- JSON responses with operation status
- Uses async/await for asynchronous request handling

---

## Installation & Running

1. Install dependencies:

```bash
pip install -r requirements.txt

tests:

pytest aiohttp_py.py
