# 🌿 FeedForward — Food Waste Management System

A beginner-to-intermediate Flask web application that connects food donors with
people in need — reducing food waste while feeding communities.

---

## ✨ Features

| Feature | Description |
|---|---|
| **Donate Food** | List surplus food with name, quantity, location, type & expiry |
| **Request Food** | Post requests for food assistance with urgency levels |
| **Live Dashboard** | See all donations & requests on the homepage with real-time stats |
| **Claim / Delete** | Mark donations as claimed or remove them |
| **Flash Alerts** | Toast-style success/error notifications |
| **Sample Data** | Pre-loaded demo data on first run |
| **Responsive UI** | Works on mobile, tablet, and desktop |

---

## 🗂️ Project Structure

```
food_waste_project/
├── app.py                  ← Flask backend (routes + logic)
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
├── templates/
│   ├── index.html          ← Homepage (donations + requests feed)
│   ├── donate.html         ← Add donation form
│   └── request.html        ← Add food request form
└── static/
    └── style.css           ← All styles (modern organic theme)
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher installed
- pip (comes with Python)

### Step 1 — Clone / Download the project
```bash
# If you have the zip, extract it first
cd food_waste_project
```

### Step 2 — Create a virtual environment (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the app
```bash
python app.py
```

### Step 5 — Open in browser
```
http://127.0.0.1:5000
```

That's it! 🎉 The app loads with sample data pre-filled so you can explore immediately.

---

## 📸 Pages

| Route | Page |
|---|---|
| `/` | Homepage — lists all donations & requests |
| `/donate` | Add a new food donation |
| `/request` | Post a food request |
| `/claim/<id>` | Mark a donation as claimed |
| `/delete/<id>` | Remove a donation |

---

## 🔧 Tech Stack

- **Backend**: Python 3 + Flask
- **Frontend**: HTML5, CSS3 (Flexbox/Grid), Vanilla JavaScript
- **Fonts**: Playfair Display + DM Sans (Google Fonts)
- **Storage**: In-memory Python lists (no database required)

---

## 📝 Notes for Students

- Data is **stored in memory** — it resets when you restart `app.py`.
- To persist data, replace the lists in `app.py` with SQLite using Flask-SQLAlchemy.
- The `seed_data()` function in `app.py` adds sample entries on startup — remove it to start fresh.
- `debug=True` in `app.run()` enables auto-reload during development. Turn it off for production.

---

## 🌱 Possible Extensions

1. **Database** — Add SQLite/PostgreSQL for permanent storage
2. **Login/Auth** — Add user accounts with Flask-Login
3. **Search & Filter** — Filter donations by food type or location
4. **Email Alerts** — Notify donors when their item is claimed
5. **Google Maps** — Embed maps for pickup locations
6. **Image Upload** — Let donors upload photos of food

---

*Built with 💚 as a beginner Flask project for the ACSAI0712 NLP / Web Dev course.*
