"""
Apothecary Core — Real Data Seed Script
Run: python seed_real_data.py
"""
from app import create_app
from app.models.models import db, Substance, Interaction, Symptom, SymptomSubstanceMapping, Scholar, MechanismNode

def seed():
    app = create_app()
    with app.app_context():
        print("Seeding real pharmacological data...")

        # --- SUBSTANCES ---
        substances_data = [
            # (name, category, description, mechanism, half_life, toxicity_level, primary_organ, molar_mass, bioavailability)
            ("Warfarin", "remedy", "Anticoagulant used to prevent blood clots.", "Inhibits Vitamin K epoxide reductase, blocking clotting factors II, VII, IX, X.", 40.0, 3, "liver", 308.3, 97.0),
            ("Aspirin", "remedy", "NSAID and antiplatelet agent.", "Irreversibly inhibits COX-1 and COX-2, reducing prostaglandin synthesis.", 0.25, 2, "stomach", 180.2, 80.0),
            ("Morphine", "painkiller", "Opioid analgesic for severe pain.", "Binds mu-opioid receptors in the CNS, inhibiting pain signal transmission.", 2.0, 7, "cns", 285.3, 30.0),
            ("Paracetamol", "remedy", "Analgesic and antipyretic agent.", "Central COX inhibition and endocannabinoid modulation.", 2.5, 4, "liver", 151.2, 90.0),
            ("Ibuprofen", "remedy", "NSAID for pain and inflammation.", "Reversible COX-1 and COX-2 inhibitor.", 2.0, 3, "stomach", 206.3, 80.0),
            ("Diazepam", "remedy", "Benzodiazepine anxiolytic and anticonvulsant.", "Potentiates GABA-A receptor activity, enhancing chloride influx.", 43.0, 5, "cns", 284.7, 97.0),
            ("Metformin", "remedy", "Biguanide antidiabetic.", "Activates AMPK, inhibits hepatic gluconeogenesis.", 6.0, 2, "liver", 129.2, 55.0),
            ("St. John's Wort", "herb", "Herbal antidepressant used for mild depression.", "Induces CYP3A4 and P-glycoprotein, increasing drug metabolism.", 24.0, 2, "liver", 504.9, 14.0),
            ("Digoxin", "remedy", "Cardiac glycoside for heart failure.", "Inhibits Na+/K+-ATPase, increasing intracellular calcium.", 36.0, 8, "heart", 780.9, 70.0),
            ("Lithium Carbonate", "remedy", "Mood stabilizer for bipolar disorder.", "Inhibits inositol monophosphatase, modulating neurotransmitter signaling.", 24.0, 6, "kidney", 73.9, 100.0),
            ("Sertraline", "remedy", "SSRI antidepressant.", "Selective serotonin reuptake inhibition at SERT.", 26.0, 3, "cns", 342.7, 44.0),
            ("Tramadol", "painkiller", "Opioid analgesic with SNRI properties.", "Weak mu-opioid agonist and norepinephrine/serotonin reuptake inhibitor.", 6.0, 5, "cns", 263.4, 75.0),
            ("Amiodarone", "remedy", "Class III antiarrhythmic.", "Blocks potassium channels, prolonging cardiac action potential.", 53.0, 7, "heart", 645.3, 50.0),
            ("Lisinopril", "remedy", "ACE inhibitor for hypertension.", "Inhibits angiotensin-converting enzyme, reducing angiotensin II.", 12.0, 2, "kidney", 405.5, 25.0),
            ("Hydrochlorothiazide", "remedy", "Thiazide diuretic.", "Inhibits NaCl cotransporter in distal tubule, increasing urine output.", 10.0, 2, "kidney", 297.7, 70.0),
            ("Atropa Belladonna", "poison", "Deadly nightshade alkaloid extract.", "Competitive muscarinic acetylcholine receptor antagonist.", 2.5, 9, "cns", 289.4, 90.0),
            ("Strychnine", "poison", "Convulsant alkaloid from Strychnos nux-vomica.", "Antagonizes glycine receptors in spinal cord, causing hyperexcitability.", 10.0, 10, "cns", 334.4, 95.0),
            ("Arsenic Trioxide", "poison", "Historic poison and modern leukemia treatment.", "Induces apoptosis via mitochondrial pathway and ROS generation.", 60.0, 9, "liver", 197.8, 95.0),
            ("Digitalis Purpurea", "plant_toxin", "Foxglove cardiac glycoside.", "Inhibits cardiac Na+/K+-ATPase, inotropic effect at therapeutic doses.", 36.0, 8, "heart", 764.9, 65.0),
            ("Opium Poppy Extract", "plant_toxin", "Raw alkaloid mixture from Papaver somniferum.", "Mixed opioid receptor agonism.", 4.0, 7, "cns", 299.4, 40.0),
            ("Cocaine Hydrochloride", "poison", "Alkaloid CNS stimulant.", "Blocks dopamine, norepinephrine, and serotonin reuptake.", 1.0, 8, "cns", 339.8, 92.0),
            ("Curare", "poison", "Arrow poison from Strychnos toxifera.", "Competitive antagonist of nicotinic acetylcholine receptors.", 0.5, 10, "lungs", 696.8, 0.0),
            ("Vitamin B12", "herb", "Essential cobalamin cofactor.", "Cofactor for methylmalonyl-CoA mutase and methionine synthase.", 6.0, 1, "liver", 1355.4, 56.0),
            ("Calcium Carbonate", "remedy", "Antacid and calcium supplement.", "Neutralizes gastric acid, raises intragastric pH.", 0.0, 1, "stomach", 100.1, 40.0),
            ("Silymarin", "herb", "Milk thistle hepatoprotective compound.", "Antioxidant, inhibits hepatic stellate cell activation.", 6.0, 1, "liver", 482.4, 23.0),
            ("Artemisinin", "herb", "Antimalarial from Artemisia annua.", "Reacts with heme to generate cytotoxic radicals in Plasmodium.", 2.0, 3, "liver", 282.3, 32.0),
            ("Theobromine", "herb", "Methylxanthine from Theobroma cacao.", "Phosphodiesterase inhibitor, adenosine receptor antagonist.", 7.0, 2, "heart", 180.2, 83.0),
            ("Caffeine", "herb", "Adenosine receptor antagonist stimulant.", "Non-selective antagonist of A1 and A2A adenosine receptors.", 5.0, 2, "cns", 194.2, 99.0),
            ("Heparin", "remedy", "Anticoagulant polysaccharide.", "Activates antithrombin III, neutralizing thrombin and factor Xa.", 1.5, 4, "liver", 15000.0, 0.0),
            ("Naloxone", "remedy", "Opioid antagonist used in overdose reversal.", "Competitive antagonism at mu, delta, and kappa opioid receptors.", 1.0, 1, "cns", 327.4, 2.0),
        ]

        added_subs = {}
        for d in substances_data:
            if not Substance.query.filter_by(name=d[0]).first():
                s = Substance(
                    name=d[0], category=d[1], description=d[2], mechanism=d[3],
                    half_life=d[4], toxicity_level=d[5], primary_organ=d[6],
                    molar_mass=d[7], bioavailability=d[8],
                    solubility="Aqueous", bond_energy=400.0, shelf_life=24.0, degradation_rate=0.01
                )
                db.session.add(s)
                added_subs[d[0]] = s
        db.session.commit()
        print(f"Added {len(added_subs)} substances.")

        # Refresh all for ID lookup
        all_subs = {s.name: s for s in Substance.query.all()}

        # --- REAL INTERACTIONS ---
        interactions_data = [
            ("Warfarin", "St. John's Wort", "high", 0.85, "St. John's Wort induces CYP2C9, significantly reducing Warfarin plasma levels and anticoagulant effect.", "CYP2C9 induction reduces Warfarin AUC by up to 40%. Monitor INR closely."),
            ("Warfarin", "Aspirin", "high", 0.80, "Concurrent use increases bleeding risk via dual antiplatelet and anticoagulant mechanisms.", "Aspirin inhibits COX-1 mediated thromboxane A2 while Warfarin reduces clotting factors."),
            ("Sertraline", "Tramadol", "critical", 0.95, "Risk of serotonin syndrome: agitation, hyperthermia, clonus, autonomic instability.", "Additive serotonergic effect via SERT inhibition (Sertraline) and reuptake inhibition (Tramadol)."),
            ("Metformin", "Vitamin B12", "moderate", 0.45, "Long-term Metformin use reduces Vitamin B12 absorption via ileal receptor competition.", "Metformin inhibits calcium-dependent membrane action required for B12-intrinsic factor absorption."),
            ("Digoxin", "Amiodarone", "critical", 0.90, "Amiodarone dramatically raises Digoxin plasma levels, risking toxicity (bradycardia, arrhythmia).", "Amiodarone inhibits P-glycoprotein and CYP3A4, reducing Digoxin clearance by up to 50%."),
            ("Lisinopril", "Hydrochlorothiazide", "moderate", 0.65, "Synergistic antihypertensive effect with risk of excessive hypotension.", "Dual RAAS inhibition and volume depletion via diuresis may cause acute pressure drop."),
            ("Morphine", "Diazepam", "high", 0.88, "Additive CNS and respiratory depression; risk of fatal respiratory arrest.", "Synergistic GABA potentiation (Diazepam) and opioid-mediated respiratory center suppression."),
            ("Atropa Belladonna", "Strychnine", "critical", 0.99, "Lethal combination. Anticholinergic delirium followed by spinal convulsions.", "Competing excitatory and inhibitory CNS modulation leads to uncontrolled neurological cascade."),
            ("Aspirin", "Ibuprofen", "moderate", 0.55, "Ibuprofen competitively reduces Aspirin's irreversible COX-1 inhibition.", "Competitive binding at COX-1 serine-529, reducing antiplatelet efficacy of Aspirin."),
            ("Lithium Carbonate", "Hydrochlorothiazide", "high", 0.82, "Thiazides reduce renal Lithium clearance, causing toxicity (tremor, confusion, nephrogenic DI).", "Sodium depletion triggers enhanced proximal tubular reabsorption of Lithium."),
            ("Paracetamol", "Warfarin", "moderate", 0.50, "High-dose paracetamol potentiates Warfarin anticoagulation via uncertain hepatic mechanism.", "Possible CYP2C9 metabolite interference and depletion of hepatic glutathione reserves."),
            ("Cocaine Hydrochloride", "Atropa Belladonna", "critical", 0.97, "Extreme cardiovascular toxicity: hypertensive crisis, arrhythmia.", "Dual sympathomimetic (cocaine) and anticholinergic (belladonna) cardiovascular stress."),
            ("Caffeine", "Lithium Carbonate", "moderate", 0.40, "Caffeine increases renal Lithium excretion, potentially reducing therapeutic levels.", "Xanthine diuretic effect promotes lithium clearance via enhanced urine output."),
            ("Artemisinin", "St. John's Wort", "high", 0.75, "St. John's Wort induces CYP3A4, dramatically reducing Artemisinin bioavailability.", "Accelerated first-pass CYP3A4 metabolism leads to sub-therapeutic antimalarial levels."),
            ("Heparin", "Aspirin", "high", 0.80, "Combined anticoagulant and antiplatelet action dramatically increases haemorrhagic risk.", "Heparin inhibits thrombin + factor Xa; Aspirin ablates platelet aggregation — dual haemostatic failure."),
            ("Naloxone", "Morphine", "high", 0.95, "Naloxone reverses opioid analgesia and precipitates acute withdrawal in dependent patients.", "Competitive mu-opioid receptor displacement; precipitates adrenergic storm in opioid-dependent state."),
        ]

        added_int = 0
        for d in interactions_data:
            a, b = all_subs.get(d[0]), all_subs.get(d[1])
            if a and b and not Interaction.query.filter_by(substance_a_id=a.id, substance_b_id=b.id).first():
                db.session.add(Interaction(
                    substance_a_id=a.id, substance_b_id=b.id,
                    severity=d[2], risk_score=d[3], description=d[4], mechanism=d[5]
                ))
                added_int += 1
        db.session.commit()
        print(f"Added {added_int} interactions.")

        # --- SYMPTOMS ---
        symptoms_data = [
            ("Nausea", "Feeling of unease in the stomach; urge to vomit."),
            ("Dizziness", "Sensation of spinning or loss of balance."),
            ("Headache", "Pain or pressure in the head region."),
            ("Tachycardia", "Abnormally rapid heart rate exceeding 100 BPM."),
            ("Fatigue", "Persistent tiredness not relieved by rest."),
            ("Jaundice", "Yellowing of skin and eyes due to bilirubin accumulation."),
            ("Seizures", "Sudden uncontrolled electrical disturbance in the brain."),
            ("Hallucinations", "Perception of sensations without external stimulus."),
            ("Bradycardia", "Heart rate below 60 BPM; associated with cardiac glycoside toxicity."),
            ("Respiratory Depression", "Reduced rate or depth of breathing."),
            ("Tremors", "Involuntary rhythmic muscle contractions."),
            ("Miosis", "Abnormal constriction of the pupil; classic opioid sign."),
            ("Hypotension", "Abnormally low blood pressure."),
            ("Confusion", "Impaired ability to think clearly; disorientation."),
            ("Diaphoresis", "Excessive sweating, often indicating toxidrome."),
        ]

        added_sym = 0
        for name, desc in symptoms_data:
            if not Symptom.query.filter_by(name=name).first():
                db.session.add(Symptom(name=name, description=desc))
                added_sym += 1
        db.session.commit()
        print(f"Added {added_sym} symptoms.")

        # --- SYMPTOM MAPPINGS ---
        mappings = [
            ("Morphine", ["Miosis", "Respiratory Depression", "Confusion", "Nausea"]),
            ("Warfarin", ["Fatigue", "Nausea"]),
            ("Digoxin", ["Bradycardia", "Nausea", "Confusion"]),
            ("Sertraline", ["Nausea", "Headache", "Diaphoresis"]),
            ("Tramadol", ["Seizures", "Nausea", "Dizziness", "Diaphoresis"]),
            ("Atropa Belladonna", ["Hallucinations", "Tachycardia", "Confusion"]),
            ("Strychnine", ["Seizures", "Tremors"]),
            ("Lithium Carbonate", ["Tremors", "Confusion", "Nausea"]),
            ("Paracetamol", ["Jaundice", "Nausea", "Fatigue"]),
            ("Diazepam", ["Confusion", "Fatigue", "Respiratory Depression"]),
            ("Amiodarone", ["Bradycardia", "Fatigue", "Nausea"]),
            ("Cocaine Hydrochloride", ["Tachycardia", "Hallucinations", "Diaphoresis"]),
            ("Naloxone", ["Tremors", "Diaphoresis", "Tachycardia"]),
            ("Heparin", ["Fatigue", "Hypotension"]),
            ("Caffeine", ["Tachycardia", "Headache", "Tremors"]),
        ]

        all_syms = {s.name: s for s in Symptom.query.all()}
        added_map = 0
        for sub_name, sym_names in mappings:
            sub = all_subs.get(sub_name)
            if not sub: continue
            for sn in sym_names:
                sym = all_syms.get(sn)
                if sym and not SymptomSubstanceMapping.query.filter_by(substance_id=sub.id, symptom_id=sym.id).first():
                    db.session.add(SymptomSubstanceMapping(substance_id=sub.id, symptom_id=sym.id, relevance_score=0.85))
                    added_map += 1
        db.session.commit()
        print(f"Added {added_map} symptom mappings.")

        # --- SCHOLARS ---
        scholars_data = [
            ("Paracelsus", "Toxicology", "1493–1541", "Father of toxicology. Coined 'the dose makes the poison'.", "Swiss-German physician who revolutionized medical thought by integrating alchemy with clinical observation.", "Established dose-response relationships; introduced mineral-based remedies.", "Carried a pommel sword said to contain the 'elixir of life'."),
            ("Carl Wilhelm Scheele", "Chemistry", "1742–1786", "Discovered oxygen, chlorine, and numerous organic acids.", "Swedish-German apothecary who made landmark chemical discoveries despite working in poverty.", "Isolated tartaric, citric, and oxalic acids; discovered manganese and barium.", "Reportedly tasted nearly every compound he discovered — a dangerous practice."),
            ("Friedrich Sertürner", "Pharmacology", "1783–1841", "First to isolate an active alkaloid (morphine) from opium.", "German pharmacist who extracted morphine from opium in 1804, founding alkaloid chemistry.", "Isolation of morphine; pioneered alkaloid chemistry as a scientific field.", "Self-experimented with morphine with three friends, causing near-fatal overdose."),
            ("Paul Ehrlich", "Pharmacology", "1854–1915", "Father of chemotherapy. Developed Salvarsan, the first antibiotic.", "German physician who coined the term 'magic bullet' and pioneered selective toxicity.", "Developed Salvarsan (arsphenamine) for syphilis; founded immunology concepts.", "Won Nobel Prize 1908; his lab produced over 600 experimental arsenic compounds."),
            ("Alexander Fleming", "Microbiology", "1881–1955", "Discovered penicillin from Penicillium mold contamination.", "Scottish bacteriologist whose accidental laboratory observation changed medicine forever.", "Discovery of penicillin (1928); pioneered antibiotic therapy.", "The mold spore that contaminated his plate likely blew in from a lab downstairs."),
            ("Marie Curie", "Chemistry", "1867–1934", "Pioneered radioactivity research; discovered polonium and radium.", "Polish-French physicist and chemist, first woman to win a Nobel Prize (twice).", "Isolated radium and polonium; developed mobile X-ray units in WWI.", "Her lab notebooks remain too radioactive to handle safely — stored in lead-lined boxes."),
        ]

        added_sch = 0
        for d in scholars_data:
            if not Scholar.query.filter_by(name=d[0]).first():
                db.session.add(Scholar(name=d[0], field=d[1], era=d[2], summary=d[3], biography=d[4], contributions=d[5], fun_fact=d[6]))
                added_sch += 1
        db.session.commit()
        print(f"Added {added_sch} scholars.")

        # --- MECHANISM NODES ---
        nodes_data = [
            ("Warfarin",    "CYP2C9",     "enzyme",    "substrate"),
            ("Warfarin",    "VKORC1",     "enzyme",    "inhibition"),
            ("Aspirin",     "COX-1",      "enzyme",    "inhibition"),
            ("Aspirin",     "COX-2",      "enzyme",    "inhibition"),
            ("Morphine",    "MOR",        "receptor",  "agonism"),
            ("Diazepam",    "GABA-A",     "receptor",  "potentiation"),
            ("Sertraline",  "SERT",       "transporter","inhibition"),
            ("Metformin",   "AMPK",       "enzyme",    "activation"),
            ("St. John's Wort", "CYP3A4", "enzyme",    "induction"),
            ("St. John's Wort", "P-gp",   "transporter","induction"),
            ("Digoxin",     "Na/K-ATPase","enzyme",    "inhibition"),
            ("Caffeine",    "A1",         "receptor",  "antagonism"),
            ("Caffeine",    "A2A",        "receptor",  "antagonism"),
            ("Naloxone",    "MOR",        "receptor",  "antagonism"),
            ("Amiodarone",  "CYP3A4",     "enzyme",    "inhibition"),
            ("Amiodarone",  "P-gp",       "transporter","inhibition"),
        ]

        added_nodes = 0
        for sub_name, node, ntype, effect in nodes_data:
            sub = all_subs.get(sub_name)
            if sub and not MechanismNode.query.filter_by(substance_id=sub.id, node_name=node).first():
                db.session.add(MechanismNode(substance_id=sub.id, node_name=node, node_type=ntype, effect=effect))
                added_nodes += 1
        db.session.commit()
        print(f"Added {added_nodes} mechanism nodes.")

        print("\n✅ Seed complete.")
        print(f"   Substances: {Substance.query.count()}")
        print(f"   Interactions: {Interaction.query.count()}")
        print(f"   Symptoms: {Symptom.query.count()}")
        print(f"   Scholars: {Scholar.query.count()}")
        print(f"   Mechanism Nodes: {MechanismNode.query.count()}")

if __name__ == '__main__':
    seed()
