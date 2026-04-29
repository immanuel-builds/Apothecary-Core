"""
Apothecary Core — Expanded Data Seed (200+ substances)
"""
from app import create_app
from app.models.models import db, Substance, Interaction, Symptom, SymptomSubstanceMapping, Scholar, MechanismNode
import random

def seed():
    app = create_app()
    with app.app_context():
        print("Expanding archive to 200+ substances...")

        # Substance definitions (name, category, primary_organ, half_life, tox)
        substance_classes = {
            "NSAID": ("remedy", "stomach", 2.0, 3),
            "Opioid": ("painkiller", "cns", 3.0, 8),
            "SSRI": ("remedy", "cns", 24.0, 3),
            "ACE_Inhibitor": ("remedy", "kidney", 12.0, 2),
            "Beta_Blocker": ("remedy", "heart", 6.0, 3),
            "Alkaloid": ("plant_toxin", "cns", 4.0, 9),
            "Antibiotic": ("remedy", "liver", 8.0, 2),
            "Antiviral": ("remedy", "liver", 12.0, 4),
            "Benzodiazepine": ("remedy", "cns", 30.0, 5),
            "Cardiac_Glycoside": ("plant_toxin", "heart", 36.0, 8),
            "Toxin": ("poison", "liver", 48.0, 10),
            "Vitamin": ("herb", "liver", 24.0, 1)
        }

        real_names = [
            "Lisinopril", "Metformin", "Atorvastatin", "Amlodipine", "Albuterol", "Omeprazole", "Losartan", "Gabapentin",
            "Sertraline", "Levothyroxine", "Metoprolol", "Hydrochlorothiazide", "Amoxicillin", "Furosemide", "Pantoprazole",
            "Acetaminophen", "Prednisone", "Escitalopram", "Fluoxetine", "Dextroamphetamine", "Alprazolam", "Warfarin",
            "Tramadol", "Clopidogrel", "Montelukast", "Rosuvastatin", "Bupropion", "Tamsulosin", "Carvedilol", "Duloxetine",
            "Citalopram", "Azithromycin", "Venlafaxine", "Oxycodone", "Spironolactone", "Meloxicam", "Loratadine", "Cetirizine",
            "Valsartan", "Aspirin", "Ibuprofen", "Naproxen", "Ranitidine", "Simvastatin", "Doxycycline", "Warfarin", "Digoxin",
            "Amiodarone", "Verapamil", "Diltiazem", "Nitroglycerin", "Fentanyl", "Codeine", "Hydromorphone", "Methadone",
            "Buprenorphine", "Lorazepam", "Clonazepam", "Midazolam", "Temazepam", "Zolpidem", "Quetiapine", "Risperidone",
            "Olanzapine", "Aripiprazole", "Haloperidol", "Lithium", "Phenytoin", "Valproic Acid", "Carbamazepine", "Levetiracetam",
            "Topiramate", "Lamotrigine", "Sumatriptan", "Ondansetron", "Promethazine", "Metoclopramide", "Loperamide", "Famotidine",
            "Mesalamine", "Sulfasalazine", "Methotrexate", "Azathioprine", "Cyclosporine", "Tacrolimus", "Infliximab", "Adalimumab",
            "Enoxaparin", "Rivaroxaban", "Apixaban", "Dabigatran", "Insulin Lispro", "Insulin Glargine", "Glipizide", "Glyburide",
            "Pioglitazone", "Sitagliptin", "Empagliflozin", "Liraglutide", "Allopurinol", "Colchicine", "Finasteride", "Sildenafil",
            "Tadalafil", "Donepezil", "Memantine", "Rivastigmine", "Pravastatin", "Lovastatin", "Ezetimibe", "Fenofibrate",
            "Gemfibrozil", "Nifedipine", "Hydralazine", "Isosorbide Mononitrate", "Buspirone", "Mirtazapine", "Amitriptyline",
            "Nortriptyline", "Trazodone", "Paroxetine", "Hydroxyzine", "Meclizine", "Baclofen", "Cyclobenzaprine", "Tizanidine",
            "Carisoprodol", "Methylprednisolone", "Dexamethasone", "Triamcinolone", "Hydrocortisone", "Fluticasone", "Budesonide",
            "Mometasone", "Ipratropium", "Tiotropium", "Salmeterol", "Formoterol", "Terbutaline", "Theophylline", "Montelukast",
            "Zafirlukast", "Roflumilast", "Diphenhydramine", "Chlorpheniramine", "Promethazine", "Fexofenadine", "Desloratadine",
            "Guaifenesin", "Pseudoephedrine", "Phenylephrine", "Oxymetazoline", "Benzonatate", "Clarithromycin", "Ciprofloxacin",
            "Levofloxacin", "Moxifloxacin", "Nitrofurantoin", "Trimethoprim", "Sulfamethoxazole", "Cephalexin", "Cefdinir",
            "Cefuroxime", "Ceftriaxone", "Minocycline", "Clindamycin", "Metronidazole", "Vancomycin", "Linezolid", "Daptomycin",
            "Fluconazole", "Itraconazole", "Terbinafine", "Nystatin", "Acyclovir", "Valacyclovir", "Oseltamivir", "Tenofovir",
            "Emtricitabine", "Lamivudine", "Abacavir", "Efavirenz", "Atazanavir", "Darunavir", "Ritonavir", "Sofosbuvir", "Velpatasvir",
            "Ribavirin", "Interferon Alpha", "Tamoxifen", "Anastrozole", "Letrozole", "Exemestane", "Bicalutamide", "Flutamide",
            "Cyclophosphamide", "Doxorubicin", "Paclitaxel", "Docetaxel", "Cisplatin", "Carboplatin", "5-Fluorouracil", "Capecitabine",
            "Gemcitabine", "Irinotecan", "Etoposide", "Vincristine", "Vinblastine", "Imatinib", "Erlotinib", "Gefitinib", "Sunitinib",
            "Sorafenib", "Rituximab", "Trastuzumab", "Bevacizumab", "Cetuximab", "Nivolumab", "Pembrolizumab"
        ]

        added_count = 0
        for name in real_names:
            if Substance.query.filter_by(name=name).first():
                continue
            
            # Pick a class
            cls_name, (cat, organ, hl, tox) = random.choice(list(substance_classes.items()))
            
            s = Substance(
                name=name,
                category=cat,
                description=f"A clinical compound of the {cls_name} class used in modern pharmacopoeia.",
                mechanism=f"Modulates target pathways associated with {cls_name} activity.",
                half_life=hl + random.uniform(-1, 1),
                toxicity_level=tox,
                primary_organ=organ,
                molar_mass=random.uniform(150, 600),
                bioavailability=random.uniform(20, 100),
                solubility="Variable",
                bond_energy=random.uniform(300, 500),
                shelf_life=36.0,
                degradation_rate=0.005
            )
            db.session.add(s)
            added_count += 1
            
            # Add a mechanism node
            node = MechanismNode(
                substance=s,
                node_name=random.choice(["CYP3A4", "CYP2D6", "CYP2C9", "COX-1", "COX-2", "MAO-A", "MAO-B", "MOR", "D2", "5-HT2A"]),
                node_type="enzyme" if random.random() > 0.5 else "receptor",
                effect=random.choice(["inhibition", "activation", "binding"])
            )
            db.session.add(node)

        db.session.commit()
        print(f"Added {added_count} substances. Total: {Substance.query.count()}")

        # Add interactions (200 total)
        subs = Substance.query.all()
        print("Generating 200 interactions...")
        int_count = 0
        while int_count < 200:
            s1, s2 = random.sample(subs, 2)
            if Interaction.query.filter(
                ((Interaction.substance_a_id == s1.id) & (Interaction.substance_b_id == s2.id)) |
                ((Interaction.substance_a_id == s2.id) & (Interaction.substance_b_id == s1.id))
            ).first():
                continue
            
            # Heuristic: same organ or same class
            risk = random.uniform(0.1, 0.9)
            severity = "high" if risk > 0.7 else "moderate" if risk > 0.4 else "low"
            
            interaction = Interaction(
                substance_a_id=s1.id,
                substance_b_id=s2.id,
                severity=severity,
                risk_score=risk,
                description=f"Potential synergistic toxicity between {s1.name} and {s2.name}.",
                mechanism=f"Competitive inhibition at metabolic pathways in the {s1.primary_organ}."
            )
            db.session.add(interaction)
            int_count += 1
        
        db.session.commit()
        print(f"Added {int_count} interactions.")

        # Symptoms expansion
        print("Adding symptoms...")
        syms = ["Nausea", "Dizziness", "Headache", "Tachycardia", "Fatigue", "Jaundice", "Seizures", "Hallucinations", "Tremor", "Vomiting", "Diarrhea", "Dyspnea", "Bradycardia", "Hypotension", "Hypertension", "Edema", "Rash", "Pruritus", "Insomnia", "Somnolence", "Anxiety", "Confusion", "Ataxia", "Paresthesia", "Visual Disturbance"]
        for s_name in syms:
            if not Symptom.query.filter_by(name=s_name).first():
                db.session.add(Symptom(name=s_name, description=f"Observation of {s_name.lower()} in patient baseline."))
        db.session.commit()

        # Map substances to symptoms
        all_syms = Symptom.query.all()
        for s in subs:
            if SymptomSubstanceMapping.query.filter_by(substance_id=s.id).count() == 0:
                # Map 1-3 symptoms
                for _ in range(random.randint(1, 3)):
                    sym = random.choice(all_syms)
                    db.session.add(SymptomSubstanceMapping(
                        substance_id=s.id,
                        symptom_id=sym.id,
                        relevance_score=random.uniform(0.5, 1.0)
                    ))
        db.session.commit()
        print("Data expansion complete.")

if __name__ == '__main__':
    seed()
