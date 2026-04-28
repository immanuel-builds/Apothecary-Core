import random
from app import create_app
from app.models.models import db, Scholar, MechanismNode, Substance

def expand():
    app = create_app()
    with app.app_context():
        # Add Scholars
        scholars = [
            {
                'name': 'Paracelsus',
                'field': 'Toxicology',
                'era': 'Renaissance (1493-1541)',
                'summary': 'The Father of Toxicology.',
                'biography': 'Paracelsus was a Swiss physician, alchemist, and astrologer. He is credited with the famous aphorism: "The dose makes the poison."',
                'contributions': 'Introduced the use of chemicals and minerals in medicine. Established the concept of specific causes for specific diseases.',
                'fun_fact': 'His real name was Philippus Aureolus Theophrastus Bombastus von Hohenheim.'
            },
            {
                'name': 'Oswald Schmiedeberg',
                'field': 'Pharmacology',
                'era': '19th Century (1838-1921)',
                'summary': 'The Father of Modern Pharmacology.',
                'biography': 'A German pharmacologist who helped develop pharmacology as a rigorous scientific discipline independent of other medical fields.',
                'contributions': 'Studied digitalis and muscarine. Trained over 120 students who went on to lead pharmacology departments worldwide.',
                'fun_fact': 'He spent much of his career at the University of Strasbourg.'
            },
            {
                'name': 'Antoine Lavoisier',
                'field': 'Chemistry',
                'era': '18th Century (1743-1794)',
                'summary': 'The Father of Modern Chemistry.',
                'biography': 'A French nobleman and chemist central to the 18th-century chemical revolution.',
                'contributions': 'Named oxygen and hydrogen. Established the law of conservation of mass.',
                'fun_fact': 'He was executed by guillotine during the French Revolution.'
            }
        ]

        for s_data in scholars:
            if not Scholar.query.filter_by(name=s_data['name']).first():
                scholar = Scholar(**s_data)
                db.session.add(scholar)

        db.session.commit()

        # Add some Mechanism Nodes for the first 50 substances
        substances = Substance.query.limit(50).all()
        node_names = ['CYP3A4', 'CYP2D6', 'COX-1', 'COX-2', 'Mu-Opioid Receptor', 'GABA-A', 'H1 Receptor']
        node_types = ['enzyme', 'receptor', 'enzyme', 'enzyme', 'receptor', 'receptor', 'receptor']
        effects = ['inhibition', 'binding', 'activation', 'induction']

        for sub in substances:
            if not sub.mechanism_nodes:
                for _ in range(random.randint(2, 4)):
                    idx = random.randint(0, len(node_names)-1)
                    node = MechanismNode(
                        substance_id=sub.id,
                        node_name=node_names[idx],
                        node_type=node_types[idx],
                        effect=random.choice(effects)
                    )
                    db.session.add(node)

        db.session.commit()
        print("Expansion complete!")

if __name__ == '__main__':
    expand()
