# ✨ Quote Generator with History

A web application that generates random inspirational quotes using an external API and stores quote history in an SQLite database.

## Features

- Generate random quotes.
- Display quote author.
- Store quotes in SQLite database.
- Display the last 10 quotes.
- Prevent duplicate quotes.
- Handle API failures with a friendly message.
- Preserve quote history after restarting the application.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- DummyJSON API

## Installation

1. Clone the repository.

2. Install required packages:

   pip install flask requests

3. Run the application:

   python app.py

4. Open your browser and visit:

   http://127.0.0.1:5000

## Database

SQLite database stores:
- Quote text
- Author
- Fetch date and time

## API

https://dummyjson.com/quotes/random

## Author

Kavya