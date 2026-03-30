# Airplane Revenue System

A strict Python/Flask web application for calculating airplane revenue based on passenger counts, distance flown, and aircraft type.

## Tech Stack
* **Backend:** Python 3, Flask
* **Frontend:** HTML5, Jinja2 Templates, CSS3
* **Styling:** Bootstrap 5 (via CDN)
* **Validation:** Native HTML5 validation (No JavaScript)

## Folder Structure
```
.
├── app.py
├── requirements.txt
├── README.md
├── static/
│   └── style.css
└── templates/
    ├── index.html
    └── result.html
```

## Setup Instructions

1. **Ensure Python is installed** (Python 3.8+ recommended).
2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```bash
   python app.py
   ```
5. **Access the application:**
   Open your web browser and navigate to `http://127.0.0.1:3000`
