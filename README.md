# Quick Notes Application

A simple and user-friendly note-taking application built using Python, Flask, SQLite, HTML, CSS and JavaScript.

## Features

- Create and save notes instantly.
- View all saved notes.
- Store notes permanently using SQLite database.
- Display newest notes first.
- Reject empty notes on the server.
- Save and load notes using Fetch API.
- Update the notes list without reloading the page.

## Technologies Used

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Communication:** Fetch API
- **Testing:** Python Requests

## Project Structure

```text
quick_notes/
│
├── static/
│   ├── app.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── check_notes.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshot.png
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd quick_notes
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/notes` | Retrieve all saved notes in JSON format |
| POST | `/notes` | Create and save a new note |

### POST Request Example

```json
{
  "text": "My first note"
}
```

### GET Response Example

```json
[
  {
    "id": 1,
    "text": "My first note",
    "created_at": "2026-12-08 21:39:48"
  }
]
```

## Database

The application uses SQLite to store notes.

The notes table contains:

| Column | Description |
|---|---|
| id | Unique note ID |
| text | Note content |
| created_at | Date and time of creation |

## Testing

Make sure the Flask server is running.

Open another terminal and execute:

```bash
python check_notes.py
```

The testing script checks:

- Server connection
- GET API
- Empty note validation
- POST API
- Saved note retrieval
- Newest-first ordering

## Application Screenshot

![Quick Notes Application](screenshot.png)

## Author

Created as part of a Python Backend Development Internship Task.