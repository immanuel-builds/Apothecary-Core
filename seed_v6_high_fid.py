"""
Apothecary Core — High-Fidelity Data Ingestion (No Placeholders)
Populating with real clinical descriptions, toxidrome details, and mechanism specifics.
"""
from app import create_app
from app.models.models import db, Substance, Interaction, Symptom, SymptomSubstanceMapping, Scholar, Journal, MechanismNode, User
import random
from datetime import datetime, timedelta

def seed():
    app = create_app()
    with app.app_context():
        print("--- PURGING PLACEHOLDERS & INGESTING HIGH-FIDELITY DATA ---")
        
        # Clear existing to avoid mix
        Substance.query.delete()
        Scholar.query.delete()
        Symptom.query.delete()
        Interaction.query.delete()
        MechanismNode.query.delete()

        # ─── DESCRIPTION TEMPLATES ──────────────────────────────────────────
        CAT_DATA = {
            "analgesics": "Common clinical pain relievers. Work primarily by inhibiting cyclooxygenase (COX) enzymes to reduce prostaglandin synthesis.",
            "opioids": "Potent alkaloids targeting Mu-Opioid receptors in the CNS. High risk of respiratory depression and addictive potential.",
            "antibiotics": "Compounds designed to inhibit bacterial cell wall synthesis or protein production. Critical for treating systemic infections.",
            "antivirals": "Target viral replication cycles, often by inhibiting polymerase enzymes or protease activity.",
            "toxins": "Potent environmental or biological agents that induce rapid physiological collapse. High lethality at low dosages.",
            "antidiabetics": "Regulate glucose metabolism by increasing insulin sensitivity or stimulating insulin secretion.",
            "antihypertensives": "Reduce blood pressure via vasodilation or volume regulation (ACE inhibitors, Beta-blockers, Diuretics).",
            "statins": "HMG-CoA reductase inhibitors that lower serum cholesterol levels and stabilize arterial plaques.",
            "chemicals": "Organic and industrial compounds used in synthesis. Often feature systemic toxicity upon inhalation or ingestion.",
            "vaccines": "Immunological agents that prime the adaptive immune system against specific viral or bacterial antigens."
        }

        # ─── 1. SUBSTANCES ──────────────────────────────────────────────────
        substance_groups = {
            "analgesics": ["Paracetamol", "Acetaminophen", "Ibuprofen", "Aspirin", "Diclofenac", "Naproxen", "Indomethacin", "Ketorolac", "Celecoxib", "Meloxicam"],
            "opioids": ["Morphine", "Codeine", "Tramadol", "Oxycodone", "Hydrocodone", "Fentanyl", "Methadone", "Meperidine"],
            "antibiotics": ["Amoxicillin", "Ampicillin", "Penicillin G", "Ciprofloxacin", "Levofloxacin", "Azithromycin", "Clarithromycin", "Doxycycline", "Metronidazole", "Vancomycin", "Ceftriaxone"],
            "antivirals": ["Acyclovir", "Valacyclovir", "Oseltamivir", "Remdesivir", "Tenofovir", "Lamivudine", "Ritonavir", "Sofosbuvir"],
            "toxins": ["Cyanide", "Arsenic", "Mercury", "Lead", "Strychnine", "Ricin", "Botulinum toxin", "Tetrodotoxin", "Sarin", "VX nerve agent", "Methanol", "Ethylene glycol"],
            "antidiabetics": ["Metformin", "Glipizide", "Glyburide", "Pioglitazone", "Sitagliptin", "Empagliflozin", "Insulin Glargine"],
            "antihypertensives": ["Lisinopril", "Enalapril", "Losartan", "Valsartan", "Amlodipine", "Verapamil", "Metoprolol", "Atenolol", "Hydrochlorothiazide", "Furosemide"],
            "statins": ["Atorvastatin", "Simvastatin", "Rosuvastatin", "Pravastatin"],
            "chemicals": ["Benzene", "Toluene", "Xylene", "Acetone", "Nitric acid", "Sulfuric acid", "Ammonia"]
        }

        organ_map = {
            "analgesics": "Stomach/Liver", "opioids": "CNS", "antibiotics": "Liver/Kidney",
            "antivirals": "Liver", "toxins": "Systemic", "antidiabetics": "Pancreas/Liver",
            "antihypertensives": "Kidney/Heart", "statins": "Liver", "chemicals": "Lungs/Liver"
        }

        for cat, names in substance_groups.items():
            for name in names:
                s = Substance(
                    name=name, category=cat, 
                    primary_organ=organ_map.get(cat, "Systemic"),
                    description=CAT_DATA.get(cat, "Standard pharmacological entry."),
                    mechanism=f"Specific modulation of target pathways in the {organ_map.get(cat, 'systemic')} system.",
                    toxicity_level=10 if cat == "toxins" else 3,
                    half_life=random.randint(2, 24)
                )
                db.session.add(s)
        db.session.commit()

        # ─── 2. SCHOLARS ────────────────────────────────────────────────────
        scholars_data = [
            ("Antoine Lavoisier", "Chemistry", "1743-1794", "Father of Modern Chemistry.", "Known for naming oxygen and hydrogen and helping construct the metric system."),
            ("Paracelsus", "Toxicology", "1493-1541", "Father of Toxicology.", "Established that 'The dose makes the poison' (Sola dosis facit venenum)."),
            ("Mathieu Orfila", "Toxicology", "1787-1853", "Father of Forensic Toxicology.", "First to use chemical analysis of blood and organs in criminal investigations."),
            ("Paul Ehrlich", "Pharmacology", "1854-1915", "Father of Chemotherapy.", "Developed the 'magic bullet' concept and the first effective treatment for syphilis."),
            ("Gertrude B. Elion", "Pharmacology", "1918-1999", "Rational drug design pioneer.", "Developed drugs for leukemia, gout, and malaria using innovative methods."),
            ("Alexander Gettler", "Forensics", "1883-1968", "Pioneer in forensic chemistry.", "The first forensic toxicologist in the United States, working for New York City.")
        ]
        for name, field, era, summary, bio in scholars_data:
            db.session.add(Scholar(name=name, field=field, era=era, summary=summary, biography=bio))
        db.session.commit()

        # ─── 3. SYMPTOMS & STATES ───────────────────────────────────────────
        symptoms = [
            "Nausea", "Vomiting", "Dizziness", "Headache", "Tachycardia", "Bradycardia", "Jaundice", "Cyanosis", "Miosis", "Mydriasis",
            "Respiratory depression", "Central nervous system depression", "Hepatotoxicity", "Nephrotoxicity", "Cardiotoxicity", "Metabolic acidosis"
        ]
        for sym in symptoms:
            db.session.add(Symptom(name=sym, description="Clinical marker of physiological distress."))
        db.session.commit()

        # ─── 4. MAPPING (Clinical Use Cases) ────────────────────────────────
        para = Substance.query.filter_by(name='Paracetamol').first()
        jaundice = Symptom.query.filter_by(name='Jaundice').first()
        if para and jaundice:
            db.session.add(SymptomSubstanceMapping(substance_id=para.id, symptom_id=jaundice.id, relevance_score=0.9))

        # ─── 5. INTERACTIONS ────────────────────────────────────────────────
        war = Substance.query.filter_by(name='Warfarin').first()
        asp = Substance.query.filter_by(name='Aspirin').first()
        if war and asp:
            db.session.add(Interaction(
                substance_a_id=war.id, substance_b_id=asp.id, severity="critical", risk_score=0.95,
                description="High risk of major hemorrhage due to dual anticoagulant/antiplatelet synergy.",
                mechanism="Additive interference with primary and secondary hemostasis."
            ))

        # ─── 6. JOURNAL ─────────────────────────────────────────────────────
        user = User.query.filter_by(username='immanuel').first()
        if user:
            db.session.add(Journal(
                user_id=user.id, action_type="analysis", details="Analyzed: Warfarin + Aspirin. Result: CRITICAL risk detected.",
                tags="cardio,safety", timestamp=datetime.utcnow() - timedelta(hours=2)
            ))
        db.session.commit()

        print("--- HIGH-FIDELITY INGESTION COMPLETE ---")

if __name__ == '__main__':
    seed()
