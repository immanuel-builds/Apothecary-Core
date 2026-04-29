# Apothecary Core

A **Dark Academic** pharmacological intelligence platform for compound interaction analysis, clinical reasoning, simulation, and historical research. Built with Flask + SQLite.

---

## Quick Start

```bash
# 1. Clone and set up
cd "Apothecary core"
python -m venv venv
venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python run.py
```

Visit `http://localhost:5000`

---

## Seeding the Database

```bash
# Seed with real compound data (30 substances, 16 interactions, 6 scholars)
python seed_real_data.py

# OR seed with large synthetic dataset (2100 substances, 6300 interactions)
python populate_db.py
```

> Run `seed_real_data.py` first — it contains pharmacologically accurate data.

---

## Project Structure

```
Apothecary core/
├── app/
│   ├── __init__.py              # App factory, extensions
│   ├── models/
│   │   └── models.py            # SQLAlchemy models
│   ├── routes/
│   │   ├── main.py              # Page routes
│   │   ├── api.py               # REST API endpoints
│   │   ├── auth.py              # Login / Register
│   │   └── scholars.py          # Scholar archive routes
│   ├── services/
│   │   ├── interaction_service.py   # Multi-drug interaction engine
│   │   ├── clinical_service.py      # Reasoning tree synthesis
│   │   ├── simulation_service.py    # Pharmacokinetic simulation
│   │   └── pattern_service.py       # Recommendation engine
│   ├── static/
│   │   ├── js/
│   │   │   ├── bioscope.js      # D3.js mechanism graph
│   │   │   ├── lab.js           # Interaction analysis UI
│   │   │   ├── clinical.js      # Clinical diagnosis UI
│   │   │   ├── simulation.js    # Simulation controls
│   │   │   ├── cache.js         # SmartCache offline wrapper
│   │   │   └── animations.js    # Page transition utilities
│   │   └── css/                 # (Tailwind CDN used; extend here)
│   └── templates/
│       ├── base.html            # Master layout (topnav, footer)
│       ├── index.html           # Public landing page
│       ├── dashboard.html       # Researcher dashboard
│       ├── analyzer.html        # Interaction analysis
│       ├── simulation.html      # Pharmacokinetic simulator
│       ├── clinical.html        # Clinical reasoning engine
│       ├── learn.html           # Scholarly archive & education
│       ├── journal.html         # Personal research journal
│       ├── builder.html         # Compound builder (PubChem API)
│       ├── settings.html        # Intelligence settings
│       └── scholars.html        # Historical scholars archive
├── seed_real_data.py            # ⭐ Real compound seed script
├── populate_db.py               # Synthetic bulk seed script
├── requirements.txt
└── run.py
```

---

## Database Models

| Model | Description |
|-------|-------------|
| `User` | Researcher account with role (guest / student / professional) |
| `Substance` | Compound with pharmacokinetic properties |
| `Interaction` | Drug-drug interaction pair with severity and mechanism |
| `Symptom` | Clinical symptom |
| `SymptomSubstanceMapping` | Relevance-scored symptom↔substance link |
| `Scholar` | Historical pharmacologist / chemist |
| `Journal` | Per-user activity log with tags for pattern detection |
| `MechanismNode` | Enzyme / receptor / transporter nodes per substance |

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/substances` | List all substances |
| GET | `/symptoms` | List all symptoms |
| POST | `/analyze` | Multi-drug interaction analysis |
| POST | `/diagnose` | Clinical symptom reasoning |
| POST | `/simulate` | Pharmacokinetic simulation |
| GET | `/api/bioscope` | Mechanism graph data (D3) |
| GET | `/api/heatmap` | Interaction risk matrix |
| GET | `/api/journal` | User journal entries |
| POST | `/api/journal` | Add journal entry |
| GET | `/api/recommendations` | Pattern-detected compound suggestions |
| GET | `/api/builder/search?q=` | PubChem compound search |
| POST | `/api/builder/save` | Save custom compound |
| GET | `/api/scholars` | Historical scholars |

---

## Missing Assets / To-Do

See `docs/ASSETS.md` for the full asset checklist.

---

## Tech Stack

- **Backend**: Flask, SQLAlchemy, Flask-Login, Flask-Limiter, Flask-Caching
- **Frontend**: Tailwind CSS (CDN), D3.js, Anime.js, Material Symbols
- **Database**: SQLite (development) — swap `DATABASE_URL` env var for PostgreSQL
- **External APIs**: PubChem REST API (with local fallback)

---

## License

Research use only. © 2005–2026 Apothecary Core.
