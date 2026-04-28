# Rebuilding Apothecary Core

To rebuild or extend this system:

1. **Database Schema**: Modify `app/models/models.py`.
2. **Data Ingestion**: Update `populate_db.py` to pull from real APIs (OpenFDA, PubChem).
3. **Frontend Aesthetic**: Edit `app/static/css/style.css` for the parchment theme.
4. **New Modules**: Create a new service in `app/services/` and add a corresponding JS file in `app/static/js/`.
