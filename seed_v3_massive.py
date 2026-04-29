"""
Apothecary Core — Massive Data Seed (200+ of everything)
"""
from app import create_app
from app.models.models import db, Substance, Interaction, Symptom, SymptomSubstanceMapping, Scholar, Journal, MechanismNode, User
import random
from datetime import datetime, timedelta

def seed():
    app = create_app()
    with app.app_context():
        print("INITIATING MASSIVE DATA INGESTION...")

        # 1. Expand Substances (200+ across all categories)
        categories = [
            "compound", "chemical", "drug", "toxin", "poison", 
            "antibacterial", "antioxidant", "antivirus", "vaccine"
        ]
        
        # Real-ish names for diversity
        names_pool = [
            # Antibacterials
            "Amoxicillin", "Ciprofloxacin", "Azithromycin", "Doxycycline", "Clarithromycin", "Metronidazole", "Cephalexin", "Levofloxacin", "Sulfamethoxazole", "Trimethoprim", "Nitrofurantoin", "Vancomycin", "Linezolid", "Clindamycin", "Moxifloxacin", "Tetracycline", "Gentamicin", "Tobramycin", "Ceftriaxone", "Meropenem",
            # Antivirals
            "Acyclovir", "Oseltamivir", "Tenofovir", "Emtricitabine", "Valacyclovir", "Remdesivir", "Sofosbuvir", "Velpatasvir", "Ritonavir", "Atazanavir", "Darunavir", "Efavirenz", "Lamivudine", "Abacavir", "Nevirapine", "Zidovudine", "Lopinavir", "Entecavir", "Ganciclovir", "Foscarnet",
            # Toxins/Poisons
            "Ricin", "Batrachotoxin", "Botulinum", "Sarid", "VX-Agent", "Cyanide", "Arsenic", "Mercury", "Lead", "Polonium-210", "Aflatoxin", "Amatoxin", "Tetrodotoxin", "Strychnine", "Aconitine", "Digitoxin", "Curare", "Anthrax-Toxin", "Tetanospasmin", "Scombrotoxin",
            # Antioxidants
            "Glutathione", "Resveratrol", "Quercetin", "Lycopene", "Beta-Carotene", "Alpha-Tocopherol", "Ascorbic-Acid", "Selenium", "Coenzyme-Q10", "Anthocyanin", "Lutein", "Zeaxanthin", "Astaxanthin", "Flavonoid", "Catechin", "EGCG", "Silymarin", "Curcumin", "Melatonin", "Superoxide-Dismutase",
            # Vaccines (Represented as entries)
            "mRNA-1273", "BNT162b2", "Ad26.COV2.S", "ChAdOx1", "Vaxzevria", "Sputnik-V", "Covaxin", "Gardasil-9", "Prevnar-13", "Shingrix", "MenB-4C", "Hib-PRP-T", "MMR-II", "Varivax", "Havrix", "Engerix-B", "Fluzone", "RotaTeq", "Ixiaro", "Stamaril",
            # General Drugs (Cardio, CNS, etc.)
            "Lisinopril", "Metformin", "Atorvastatin", "Amlodipine", "Omeprazole", "Losartan", "Sertraline", "Gabapentin", "Levothyroxine", "Metoprolol", "Furosemide", "Alprazolam", "Warfarin", "Tramadol", "Montelukast", "Bupropion", "Tamsulosin", "Carvedilol", "Duloxetine", "Citalopram",
            "Oxycodone", "Venlafaxine", "Aspirin", "Ibuprofen", "Naproxen", "Diazepam", "Lorazepam", "Clonazepam", "Zolpidem", "Quetiapine", "Risperidone", "Aripiprazole", "Haloperidol", "Lithium", "Phenytoin", "Valproic-Acid", "Carbamazepine", "Levetiracetam", "Topiramate", "Lamotrigine"
        ]
        
        # Pad to 200+
        while len(names_pool) < 250:
            names_pool.append(f"Experimental-X{len(names_pool)}")

        added_subs = []
        for name in names_pool:
            if Substance.query.filter_by(name=name).first():
                continue
            cat = random.choice(categories)
            organ = random.choice(["liver", "kidney", "heart", "cns", "lungs", "stomach", "blood"])
            s = Substance(
                name=name, category=cat, primary_organ=organ,
                description=f"A detailed clinical entry for {name}, categorized as a potent {cat}.",
                mechanism=f"Inhibits target pathways localized in the {organ} system to achieve therapeutic or toxicological effect.",
                half_life=random.uniform(0.5, 72.0),
                toxicity_level=random.randint(1, 10),
                molar_mass=random.uniform(100, 800),
                bioavailability=random.uniform(10, 100),
                shelf_life=random.uniform(12, 60),
                degradation_rate=0.005
            )
            db.session.add(s)
            added_subs.append(s)
            # Add nodes
            db.session.add(MechanismNode(substance=s, node_name=random.choice(["CYP3A4", "MAO", "COX", "GABA"]), node_type="enzyme", effect="modulation"))

        db.session.commit()
        print(f"Added {len(added_subs)} substances.")

        # 2. Expand Scholars (200+)
        fields = ["Toxicologist", "Chemist", "Pharmacologist", "Biochemist", "Forensic Scientist"]
        scholar_names = [
            "Paracelsus", "Marie Curie", "Paul Ehrlich", "Alexander Fleming", "Friedrich Sertürner", "Carl Wilhelm Scheele",
            "Joseph Lister", "Louis Pasteur", "Robert Koch", "Antoine Lavoisier", "Dmitri Mendeleev", "John Dalton",
            "Michael Faraday", "James Maxwell", "Gregor Mendel", "Charles Darwin", "Sigmund Freud", "Ivan Pavlov",
            "Nikola Tesla", "Thomas Edison", "Albert Einstein", "Niels Bohr", "Werner Heisenberg", "Max Planck",
            "Enrico Fermi", "Richard Feynman", "Stephen Hawking", "Jane Goodall", "Rachel Carson", "Ada Lovelace",
            "Alan Turing", "Grace Hopper", "Katherine Johnson", "Margaret Hamilton", "Hedy Lamarr", "Rosalind Franklin",
            "James Watson", "Francis Crick", "Maurice Wilkins", "Linus Pauling", "Dorothy Hodgkin", "Barbara McClintock",
            "Edward Jenner", "Jonas Salk", "Albert Sabin", "Tu Youyou", "Yoshinori Ohsumi", "Tasuku Honjo", "James Allison"
        ]
        
        while len(scholar_names) < 200:
            scholar_names.append(f"Scholar {len(scholar_names)}")

        added_scholars = 0
        for name in scholar_names:
            if Scholar.query.filter_by(name=name).first(): continue
            fld = random.choice(fields)
            s = Scholar(
                name=name, field=fld, era=f"{random.randint(1800, 2024)}",
                summary=f"Pioneering {fld} known for significant advancements in archival science.",
                biography=f"{name} revolutionized the field of {fld} through rigorous experimentation and clinical observation.",
                contributions=f"Discovered significant pathways in {fld.lower()} and developed early protocols for substance analysis.",
                fun_fact=f"Once synthesized a compound that changed the history of {fld.lower()}."
            )
            db.session.add(s)
            added_scholars += 1
        db.session.commit()
        print(f"Added {added_scholars} scholars.")

        # 3. Expand Symptoms/Conditions/Allergies (200+)
        cond_names = [
            "Nausea", "Dizziness", "Headache", "Tachycardia", "Fatigue", "Jaundice", "Seizures", "Hallucinations",
            "Anaphylaxis", "Urticaria", "Asthma", "Dermatitis", "Hypertension", "Diabetes-Type-II", "Alzheimers",
            "Parkinsons", "Toxemia", "Acidosis", "Alkalosis", "Hypoxia", "Cyanosis", "Edema", "Arrhythmia",
            "Bradycardia", "Miosis", "Mydriasis", "Ataxia", "Paresthesia", "Insomnia", "Apnea", "Hypotension",
            "Hyperglycemia", "Hypoglycemia", "Leukopenia", "Anemia", "Thrombosis", "Embolism", "Ischemia", "Necrosis"
        ]
        
        while len(cond_names) < 200:
            cond_names.append(f"Condition-Z{len(cond_names)}")

        added_conds = 0
        for name in cond_names:
            if Symptom.query.filter_by(name=name).first(): continue
            db.session.add(Symptom(name=name, description=f"Clinical observation of {name.lower()} indicating systemic distress."))
            added_conds += 1
        db.session.commit()
        print(f"Added {added_conds} conditions.")

        # 4. Map Symptoms to Substances (ensure logic)
        all_subs = Substance.query.all()
        all_syms = Symptom.query.all()
        for s in all_subs:
            if SymptomSubstanceMapping.query.filter_by(substance_id=s.id).count() == 0:
                for _ in range(random.randint(2, 5)):
                    sym = random.choice(all_syms)
                    db.session.add(SymptomSubstanceMapping(substance_id=s.id, symptom_id=sym.id, relevance_score=random.uniform(0.6, 1.0)))
        db.session.commit()

        # 5. Populate Sample Journal History (make it feel "lived in")
        # Find the test user
        user = User.query.filter_by(username='immanuel').first() or User.query.first()
        if user and Journal.query.filter_by(user_id=user.id).count() == 0:
            print("Populating sample journal history...")
            actions = [
                ("analysis", "Analyzed synergy between Warfarin and Aspirin. High risk detected."),
                ("simulation", "Simulated 100mg dose of Digoxin over 48h window."),
                ("diagnosis", "Derived probable cause for Nausea and Dizziness: Atropa Belladonna."),
                ("analysis", "Molecular binding study: Caffeine + Lithium."),
                ("simulation", "Metabolic clearance test: Lisinopril."),
                ("analysis", "Toxicity audit: Strychnine + Cocaine."),
                ("diagnosis", "Pattern match: Jaundice and Fatigue -> Paracetamol toxicity.")
            ]
            for act, details in actions:
                db.session.add(Journal(
                    user_id=user.id, action_type=act, details=details,
                    timestamp=datetime.utcnow() - timedelta(days=random.randint(1, 10)),
                    tags="safety,toxicology,cardio"
                ))
            db.session.commit()

        print("MASSIVE SEED COMPLETE.")

if __name__ == '__main__':
    seed()
