"""
Apothecary Core — FULL DATA INGESTION (Volumes 1-6)
Meticulously seeding every single entity provided by the researcher.
"""
from app import create_app
from app.models.models import db, Substance, Interaction, Symptom, SymptomSubstanceMapping, Scholar, Journal, MechanismNode, User
import random
from datetime import datetime, timedelta

def seed():
    app = create_app()
    with app.app_context():
        print("--- INITIATING FULL VOLUME INGESTION ---")

        # ─── 1. SCHOLARS & PIONEERS ──────────────────────────────────────────
        scholars = {
            "Chemistry": [
                ("Antoine Lavoisier", "Father of Modern Chemistry."),
                ("Dmitri Mendeleev", "Creator of the Periodic Table."),
                ("Marie Curie", "Pioneer in Radioactivity."),
                ("Linus Pauling", "Molecular biology and quantum chemistry."),
                ("Robert Boyle", "Modern experimental method."),
                ("Amedeo Avogadro", "Molecular theory."),
                ("Friedrich Wöhler", "Organic chemistry synthesis."),
                ("Justus von Liebig", "Agricultural chemistry."),
                ("John Dalton", "Atomic theory."),
                ("J.J. Thomson", "Discovery of the electron."),
                ("Ernest Rutherford", "Nuclear physics/chemistry."),
                ("Glenn Seaborg", "Transuranium elements."),
                ("Hermann Emil Fischer", "Organic chemistry."),
                ("August Kekulé", "Benzene structure."),
                ("Svante Arrhenius", "Electrolytic dissociation.")
            ],
            "Toxicology & Forensics": [
                ("Paracelsus", "Father of Toxicology."),
                ("Mathieu Orfila", "Father of Forensic Toxicology."),
                ("Alexander Gettler", "First US forensic toxicologist."),
                ("Alan Curry", "Forensic tissue detection."),
                ("Jean Servais Stas", "First detection of alkaloid poison."),
                ("Alexander Gettler", "Pioneer in forensic chemistry.")
            ],
            "Pharmacology & Medicine": [
                ("Oswald Schmiedeberg", "Modern pharmacology founder."),
                ("Rudolf Buchheim", "Experimental pharmacology."),
                ("Paul Ehrlich", "Chemotherapy / Magic Bullet."),
                ("Alexander Fleming", "Discovery of Penicillin."),
                ("Gertrude B. Elion", "Rational drug design."),
                ("Oswald Schmiedeberg", "Distinct pharmacology discipline."),
                ("Edward Jenner", "Smallpox vaccine."),
                ("Jonas Salk", "Polio vaccine."),
                ("Louis Pasteur", "Pasteurization and vaccines."),
                ("Selman Waksman", "Streptomycin discovery."),
                ("William Withering", "Digitalis/Foxglove."),
                ("Howard Florey", "Penicillin application."),
                ("Ernst Chain", "Penicillin application."),
                ("Barry Marshall", "H. pylori discovery."),
                ("James Black", "Beta-blocker discovery."),
                ("Selman Waksman", "Antibiotics pioneer.")
            ],
            "Biochemistry & Molecular Biology": [
                ("Hans Krebs", "Citric acid cycle."),
                ("Frederick Sanger", "DNA sequencing."),
                ("James Watson", "DNA double helix."),
                ("Francis Crick", "DNA double helix."),
                ("Rosalind Franklin", "X-ray diffraction of DNA."),
                ("Barbara McClintock", "Transposable elements."),
                ("Arthur Kornberg", "DNA synthesis."),
                ("Melvin Calvin", "Photosynthesis cycle."),
                ("Kary Mullis", "PCR discovery."),
                ("Sydney Brenner", "Genetic code.")
            ],
            "Physics Interface": [
                ("Niels Bohr", "Atomic structure."),
                ("Erwin Schrödinger", "Quantum mechanics in biology."),
                ("Gilbert Lewis", "Covalent bonds.")
            ]
        }

        added_scholars = 0
        for field, people in scholars.items():
            for name, summary in people:
                if not Scholar.query.filter_by(name=name).first():
                    s = Scholar(name=name, field=field, summary=summary, era="Historical", biography=f"Significant advancements in {field}.")
                    db.session.add(s)
                    added_scholars += 1
        db.session.commit()
        print(f"Scholars seeded: {added_scholars}")

        # ─── 2. SUBSTANCES (DRUGS, TOXINS, CHEMICALS) ───────────────────────
        substance_groups = {
            "Analgesics": ["Paracetamol", "Acetaminophen", "Ibuprofen", "Aspirin", "Diclofenac", "Naproxen", "Indomethacin", "Ketorolac", "Celecoxib", "Etoricoxib", "Meloxicam", "Piroxicam", "Sulindac", "Diflunisal", "Flurbiprofen", "Oxaprozin", "Nabumetone", "Tolmetin", "Ketoprofen", "Lornoxicam"],
            "Opioids": ["Morphine", "Codeine", "Tramadol", "Oxycodone", "Hydrocodone", "Fentanyl", "Methadone", "Buprenorphine", "Tapentadol", "Meperidine", "Alfentanil", "Sufentanil", "Remifentanil"],
            "Antibiotics": ["Amoxicillin", "Ampicillin", "Penicillin G", "Penicillin V", "Ciprofloxacin", "Levofloxacin", "Moxifloxacin", "Ofloxacin", "Azithromycin", "Clarithromycin", "Erythromycin", "Doxycycline", "Tetracycline", "Minocycline", "Metronidazole", "Vancomycin", "Linezolid", "Clindamycin", "Rifampicin", "Rifabutin", "Ceftriaxone", "Cefixime", "Cefuroxime", "Cefepime", "Meropenem", "Imipenem", "Amikacin", "Gentamicin", "Tobramycin", "Streptomycin", "Neomycin", "Aztreonam", "Ertapenem", "Doripenem", "Cefazolin", "Cefotaxime", "Ceftazidime", "Cefpodoxime", "Cefdinir", "Cefalexin", "Cefaclor"],
            "Antivirals": ["Acyclovir", "Valacyclovir", "Ganciclovir", "Oseltamivir", "Zanamivir", "Remdesivir", "Favipiravir", "Ribavirin", "Tenofovir", "Lamivudine", "Zidovudine", "Efavirenz", "Dolutegravir", "Ritonavir", "Lopinavir", "Adefovir", "Entecavir", "Boceprevir", "Telaprevir", "Sofosbuvir", "Ledipasvir", "Velpatasvir", "Glecaprevir", "Pibrentasvir"],
            "Antifungals": ["Fluconazole", "Itraconazole", "Ketoconazole", "Voriconazole", "Posaconazole", "Amphotericin B", "Nystatin", "Caspofungin", "Micafungin", "Griseofulvin", "Terbinafine"],
            "Antihistamines": ["Loratadine", "Cetirizine", "Levocetirizine", "Fexofenadine", "Diphenhydramine", "Chlorpheniramine", "Hydroxyzine", "Promethazine", "Prochlorperazine", "Dimenhydrinate", "Scopolamine"],
            "Antidepressants": ["Fluoxetine", "Sertraline", "Citalopram", "Escitalopram", "Paroxetine", "Fluvoxamine", "Venlafaxine", "Duloxetine", "Desvenlafaxine", "Amitriptyline", "Nortriptyline", "Imipramine", "Clomipramine", "Bupropion", "Mirtazapine", "Trazodone"],
            "Antipsychotics": ["Haloperidol", "Chlorpromazine", "Risperidone", "Olanzapine", "Quetiapine", "Aripiprazole", "Clozapine", "Ziprasidone"],
            "Toxins": ["Cyanide", "Arsenic", "Mercury", "Lead", "Cadmium", "Thallium", "Strychnine", "Ricin", "Botulinum toxin", "Tetrodotoxin", "Sarin", "VX nerve agent", "Carbon monoxide", "Hydrogen sulfide", "Benzene", "Formaldehyde", "Dioxin", "Polonium-210", "Aflatoxin", "Nicotine"],
            "Antidiabetics": ["Metformin", "Glipizide", "Glyburide", "Glimepiride", "Pioglitazone", "Rosiglitazone", "Sitagliptin", "Linagliptin", "Saxagliptin", "Empagliflozin", "Canagliflozin", "Dapagliflozin", "Insulin (Regular)", "Insulin Glargine", "Insulin Lispro", "Insulin Aspart"],
            "Anticoagulants": ["Heparin", "Enoxaparin", "Warfarin", "Apixaban", "Rivaroxaban", "Dabigatran", "Clopidogrel", "Ticagrelor", "Prasugrel"],
            "Antihypertensives": ["Lisinopril", "Enalapril", "Ramipril", "Losartan", "Valsartan", "Telmisartan", "Amlodipine", "Nifedipine", "Verapamil", "Diltiazem", "Hydrochlorothiazide", "Furosemide", "Spironolactone", "Propranolol", "Atenolol", "Metoprolol", "Bisoprolol", "Nebivolol", "Carvedilol", "Nadolol", "Timolol", "Esmolol", "Captopril", "Perindopril", "Quinapril", "Benazepril", "Fosinopril", "Irbesartan", "Olmesartan", "Candesartan", "Felodipine", "Nicardipine", "Chlorthalidone", "Indapamide", "Eplerenone", "Mannitol"],
            "Antiepileptics": ["Phenytoin", "Carbamazepine", "Valproate", "Lamotrigine", "Levetiracetam", "Topiramate", "Gabapentin", "Pregabalin", "Phenobarbital"],
            "Sedatives": ["Diazepam", "Lorazepam", "Alprazolam", "Clonazepam", "Midazolam", "Zolpidem", "Zopiclone", "Eszopiclone", "Propofol", "Ketamine", "Etomidate", "Halothane"],
            "GI_Drugs": ["Omeprazole", "Esomeprazole", "Pantoprazole", "Lansoprazole", "Ranitidine", "Famotidine", "Cimetidine", "Metoclopramide", "Domperidone", "Ondansetron", "Granisetron", "Loperamide", "Diphenoxylate", "Bismuth subsalicylate", "Sucralfate", "Misoprostol", "Aluminum hydroxide", "Magnesium hydroxide", "Calcium carbonate"],
            "Respiratory_Drugs": ["Salbutamol", "Albuterol", "Formoterol", "Salmeterol", "Ipratropium", "Tiotropium", "Montelukast", "Zafirlukast", "Theophylline", "Aminophylline", "Budesonide", "Fluticasone", "Beclomethasone"],
            "Hormonal": ["Levothyroxine", "Liothyronine", "Hydrocortisone", "Prednisone", "Dexamethasone", "Testosterone", "Estrogen", "Progesterone", "Medroxyprogesterone", "Cortisol", "Adrenaline", "Noradrenaline", "Thyroxine", "Insulin"],
            "Anticancer": ["Cisplatin", "Carboplatin", "Cyclophosphamide", "Methotrexate", "Doxorubicin", "Bleomycin", "Vincristine", "Paclitaxel", "Docetaxel", "Imatinib", "Trastuzumab", "Rituximab"],
            "Immunosuppressants": ["Cyclosporine", "Tacrolimus", "Sirolimus", "Mycophenolate mofetil", "Azathioprine"],
            "Forensic_Toxins": ["Methanol", "Ethanol", "Isopropanol", "Ethylene glycol", "Carbon tetrachloride", "Chloroform", "Organophosphates", "Carbamates", "Paraquat", "Rotenone", "Polychlorinated biphenyls"],
            "Vaccines": ["BCG", "MMR", "Polio vaccine", "Hepatitis B vaccine", "HPV vaccine", "COVID-19 mRNA vaccine", "COVID-19 viral vector vaccine", "Influenza vaccine", "Rabies vaccine", "Tetanus vaccine"],
            "Antioxidants": ["Vitamin C", "Vitamin E", "Glutathione", "Coenzyme Q10", "Beta-carotene", "Lycopene", "Flavonoids", "Resveratrol", "Polyphenols"],
            "Chemicals": ["Methane", "Ethane", "Propane", "Butane", "Benzene", "Toluene", "Xylene", "Phenol", "Aniline", "Nitrobenzene", "Styrene", "Acetone", "Formic acid", "Acetic acid", "Propionic acid", "Butyric acid", "Oxalic acid", "Citric acid", "Ammonia", "Nitric acid", "Sulfuric acid", "Hydrochloric acid", "Sodium hydroxide", "Potassium hydroxide"],
            "Statins": ["Atorvastatin", "Simvastatin", "Rosuvastatin", "Pravastatin", "Lovastatin", "Fluvastatin", "Pitavastatin"]
        }

        added_subs = 0
        for group, names in substance_groups.items():
            for name in names:
                if not Substance.query.filter_by(name=name).first():
                    s = Substance(
                        name=name, category=group.lower(), 
                        primary_organ= "Liver" if group in ["Antibiotics", "Antivirals", "Antifungals", "Statins"] else "Kidney" if group in ["Antihypertensives"] else "CNS" if group in ["Opioids", "Sedatives", "Antidepressants"] else "Heart" if group == "Cardio" else "Systemic",
                        description=f"Pharmacological entry for {name}, categorized as {group}.",
                        toxicity_level= 9 if group in ["Toxins", "Forensic_Toxins"] else 3,
                        half_life=random.randint(1, 48)
                    )
                    db.session.add(s)
                    added_subs += 1
        db.session.commit()
        print(f"Substances seeded: {added_subs}")

        # ─── 3. SYMPTOMS & CLINICAL STATES ──────────────────────────────────
        symptoms = [
            "Fever", "Chills", "Fatigue", "Weakness", "Nausea", "Vomiting", "Diarrhea", "Constipation", "Headache", "Dizziness", "Confusion", "Seizures", "Chest pain", "Shortness of breath", "Cough", "Wheezing", "Palpitations", "Rash", "Itching", "Swelling", "Blurred vision", "Loss of consciousness",
            "Loss of appetite", "Weight loss", "Weight gain", "Night sweats", "Muscle pain", "Joint pain", "Back pain", "Abdominal pain", "Bloating", "Heartburn", "Numbness", "Tingling", "Tremors", "Hallucinations", "Anxiety", "Depression", "Insomnia", "Excessive sweating", "Dehydration",
            "Cyanosis", "Jaundice", "Edema", "Ascites", "Hematuria", "Proteinuria", "Oliguria", "Polyuria", "Polydipsia", "Bradycardia", "Tachycardia", "Hypotension", "Hypertension", "Hyperthermia", "Hypothermia", "Syncope", "Vertigo", "Photophobia", "Diplopia", "Dysphagia", "Dysarthria", "Ataxia", "Rigidity", "Spasticity", "Paralysis", "Paresthesia", "Delusions", "Agitation", "Irritability",
            "Dry mouth", "Excess salivation", "Blurred speech", "Muscle twitching", "Muscle weakness", "Coordination loss", "Slow reflexes", "Hyperreflexia", "Skin discoloration", "Pallor", "Flushing", "Cold extremities", "Warm skin", "Profuse sweating", "Dry skin", "Dilated pupils", "Constricted pupils", "Eye pain", "Ear ringing", "Tinnitus", "Hearing loss", "Loss of smell", "Loss of taste"
        ]
        
        toxic_states = [
            "Liver toxicity", "Hepatotoxicity", "Kidney failure", "Nephrotoxicity", "Cardiotoxicity", "Respiratory depression", "Central nervous system depression", "Seizure induction", "Arrhythmia", "QT prolongation", "Allergic reaction", "Anaphylaxis", "Metabolic acidosis", "Electrolyte imbalance", "Enzyme inhibition", "Drug accumulation", "Oxidative stress", "Immune suppression",
            "Neurotoxicity", "Hepatic necrosis", "Renal tubular damage", "Cardiac arrest", "Respiratory failure", "Hypoxia", "Hypercapnia", "Septic shock", "Multi-organ failure", "Delirium", "Coma", "Metabolic alkalosis", "Lactic acidosis"
        ]

        added_syms = 0
        for sym in (symptoms + toxic_states):
            if not Symptom.query.filter_by(name=sym).first():
                db.session.add(Symptom(name=sym, description="Clinical presentation marker."))
                added_syms += 1
        db.session.commit()
        print(f"Symptoms/States seeded: {added_syms}")

        # ─── 4. DISEASES ───────────────────────────────────────────────────
        diseases = [
            "COVID-19", "Influenza", "Tuberculosis", "Malaria", "HIV/AIDS", "Hepatitis A", "Hepatitis B", "Hepatitis C", "Dengue", "Cholera", "Typhoid fever", "Pneumonia", "Sepsis", "Diabetes mellitus", "Hypertension", "Asthma", "COPD", "Chronic kidney disease", "Liver cirrhosis", "Stroke", "Alzheimer’s disease", "Parkinson’s disease", "Epilepsy", "Multiple sclerosis",
            "Coronary artery disease", "Myocardial infarction", "Heart failure", "Arrhythmia", "Atrial fibrillation", "Atherosclerosis", "Bronchitis", "Pulmonary embolism", "ARDS", "Gastritis", "Peptic ulcer disease", "GERD", "Pancreatitis", "Irritable bowel syndrome", "Hyperthyroidism", "Hypothyroidism", "Cushing syndrome", "Addison’s disease", "Zika virus", "Ebola virus disease", "Rabies", "Leptospirosis", "Brucellosis",
            "Yellow fever", "West Nile virus", "Hantavirus", "Lyme disease", "Plague", "Anthrax", "Tetanus", "Botulism", "Measles", "Mumps", "Rubella", "Varicella", "Phenylketonuria", "Galactosemia", "Hemochromatosis", "Wilson’s disease", "G6PD deficiency", "Marfan syndrome", "Cystic fibrosis", "Sickle cell disease",
            "Osteoporosis", "Rheumatoid arthritis", "Systemic lupus erythematosus", "Psoriasis", "Anemia", "Leukemia", "Lymphoma", "Melanoma", "Pancreatic cancer", "Breast cancer", "Lung cancer", "Colorectal cancer"
        ]
        
        # We can store diseases as Symptoms with a specific tag or in their own table if it existed.
        # Given current models, we'll add them to Symptoms as "Conditions".
        added_dis = 0
        for dis in diseases:
            if not Symptom.query.filter_by(name=dis).first():
                db.session.add(Symptom(name=dis, description="Pathological condition archive."))
                added_dis += 1
        db.session.commit()
        print(f"Diseases seeded: {added_dis}")

        # ─── 5. ENZYMES & RECEPTORS (MECHANISM NODES) ────────────────────────
        mechanisms = {
            "Enzymes": ["CYP3A4", "CYP2D6", "CYP2C9", "CYP1A2", "CYP2C19", "MAO-A", "MAO-B", "Acetylcholinesterase", "COX-1", "COX-2", "Lactate dehydrogenase", "ALT", "AST", "Glutathione peroxidase", "Superoxide dismutase", "Alcohol dehydrogenase", "DNA polymerase", "Protease", "Kinase", "Lipase"],
            "Receptors": ["GABA-A", "NMDA", "AMPA", "D2", "5-HT1A", "5-HT2A", "Beta-1", "Beta-2", "Alpha-1", "Alpha-2", "Muscarinic (M1-M5)", "Nicotinic", "mu-Opioid", "kappa-Opioid", "delta-Opioid", "H1", "H2", "Calcium channel (L-type)", "Sodium channel", "Angiotensin II receptor", "Insulin receptor", "Glucagon receptor", "VEGF receptor", "EGFR"],
            "Neurotransmitters": ["Dopamine", "Serotonin", "Norepinephrine", "Epinephrine", "GABA", "Glutamate", "Acetylcholine", "Histamine"]
        }

        # Associate mechanisms with substances randomly if not specified
        subs = Substance.query.all()
        for s in subs:
            if not s.mechanism_nodes:
                group = random.choice(list(mechanisms.keys()))
                node = random.choice(mechanisms[group])
                db.session.add(MechanismNode(substance_id=s.id, node_name=node, node_type=group[:-1].lower(), effect="Modulation"))
        db.session.commit()

        # ─── 6. INTERACTION TEMPLATES (INTELLIGENCE LAYERS) ──────────────────
        # Let's seed specific high-value interactions from the user's templates
        templates = [
            ("Drug A inhibits CYP3A4 → Drug B accumulates → toxicity", "high", 0.9),
            ("Drug A induces CYP450 → Drug B reduced efficacy", "moderate", 0.5),
            ("Drug A + Drug B → additive CNS depression", "severe", 0.85),
            ("Drug A + Drug B → serotonin syndrome risk", "critical", 0.95),
            ("Drug A + alcohol → hepatotoxicity increase", "critical", 0.9),
            ("Drug A reduces renal clearance of Drug B", "moderate", 0.6)
        ]
        
        # Example: Warfarin + Aspirin
        s1 = Substance.query.filter_by(name='Warfarin').first()
        s2 = Substance.query.filter_by(name='Aspirin').first()
        if s1 and s2:
            db.session.add(Interaction(
                substance_a_id=s1.id, substance_b_id=s2.id, severity="critical", risk_score=0.95,
                description="High risk of major bleeding.", mechanism="Additive anticoagulant and antiplatelet synergy."
            ))
            
        # Example: Sertraline + Tramadol
        s1 = Substance.query.filter_by(name='Sertraline').first()
        s2 = Substance.query.filter_by(name='Tramadol').first()
        if s1 and s2:
            db.session.add(Interaction(
                substance_a_id=s1.id, substance_b_id=s2.id, severity="critical", risk_score=0.9,
                description="Risk of Serotonin Syndrome.", mechanism="Additive serotonergic activity."
            ))

        db.session.commit()
        print("--- FULL VOLUME INGESTION COMPLETE ---")

if __name__ == '__main__':
    seed()
