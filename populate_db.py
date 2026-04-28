import random
from app import create_app
from app.models.models import db, Substance, Interaction, Symptom, SymptomSubstanceMapping

def populate():
    app = create_app()
    with app.app_context():
        # Clear existing data if any (optional, but good for idempotency during dev)
        # db.drop_all()
        # db.create_all()

        categories = {
            'painkiller': ['NSAID', 'Opioid', 'Analgesic', 'Anesthetic'],
            'psychedelic': ['Tryptamine', 'Phenethylamine', 'Lysergamide', 'Dissociative'],
            'poison': ['Neurotoxin', 'Cytotoxin', 'Hemotoxin', 'Metabolic Poison'],
            'plant_toxin': ['Alkaloid', 'Glycoside', 'Terpenoid', 'Saponin'],
            'herb': ['Adaptogen', 'Sedative', 'Stimulant', 'Diuretic'],
            'leaf': ['Traditional remedy', 'Nutrient source', 'Topical agent'],
            'remedy': ['Antidote', 'Supportive care', 'Regenerative agent']
        }

        organs = ['liver', 'kidney', 'cns', 'heart', 'lungs', 'stomach']
        severities = ['low', 'moderate', 'high', 'critical']

        substances = []

        print("Generating 2100 substances...")
        for cat, subcats in categories.items():
            for i in range(300):
                subcat = random.choice(subcats)
                name = f"{cat.capitalize()}_{subcat}_{i}"
                s = Substance(
                    name=name,
                    category=cat,
                    description=f"A {cat} of the {subcat} class. Part of experimental batch {i}.",
                    mechanism=f"Inhibits {random.choice(['receptor X', 'enzyme Y', 'pathway Z'])} leading to {subcat.lower()} effects.",
                    half_life=random.uniform(0.5, 48.0),
                    toxicity_level=random.randint(1, 10),
                    primary_organ=random.choice(organs),
                    bond_energy=random.uniform(300, 600),
                    solubility=f"{random.uniform(0.1, 1.0):.2f} g/L",
                    molar_mass=random.uniform(150, 500),
                    bioavailability=random.uniform(50, 100),
                    shelf_life=random.uniform(12, 36),
                    degradation_rate=random.uniform(0.005, 0.02)
                )
                db.session.add(s)
                substances.append(s)
            db.session.commit() # Commit per category to avoid huge single transaction

        print("Generating interactions...")
        # Generate some random interactions
        all_subs = Substance.query.all()
        for i in range(6300):
            s1, s2 = random.sample(all_subs, 2)
            # Ensure no duplicate interactions for the same pair in same order
            existing = Interaction.query.filter_by(substance_a_id=s1.id, substance_b_id=s2.id).first()
            if not existing:
                severity = random.choice(severities)
                risk_score = 0.2 if severity == 'low' else 0.4 if severity == 'moderate' else 0.7 if severity == 'high' else 0.95
                interaction = Interaction(
                    substance_a_id=s1.id,
                    substance_b_id=s2.id,
                    severity=severity,
                    risk_score=risk_score,
                    description=f"Combined effect of {s1.name} and {s2.name} increases {s1.primary_organ} stress.",
                    mechanism=f"Synergistic inhibition of metabolic pathways in the {s1.primary_organ}."
                )
                db.session.add(interaction)
            if i % 1000 == 0:
                db.session.commit()
                print(f"Interactions generated: {i}")
        db.session.commit()

        print("Generating symptoms and mappings...")
        symptom_list = ['nausea', 'dizziness', 'headache', 'tachycardia', 'fatigue', 'jaundice', 'seizures', 'hallucinations']
        symptoms = []
        for name in symptom_list:
            sym = Symptom(name=name, description=f"Common symptom of {name}.")
            db.session.add(sym)
            symptoms.append(sym)
        db.session.commit()

        for s in all_subs:
            # Map each substance to 1-2 random symptoms
            mapped_symptoms = random.sample(symptoms, random.randint(1, 2))
            for sym in mapped_symptoms:
                mapping = SymptomSubstanceMapping(
                    symptom_id=sym.id,
                    substance_id=s.id,
                    relevance_score=random.uniform(0.5, 1.0)
                )
                db.session.add(mapping)
        db.session.commit()

        print("Database population complete!")

if __name__ == '__main__':
    populate()
