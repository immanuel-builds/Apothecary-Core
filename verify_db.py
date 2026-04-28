from app import create_app
from app.models.models import Substance, Interaction, Symptom

app = create_app()
with app.app_context():
    print(f'Total substances: {Substance.query.count()}')
    for cat in ['painkiller', 'psychedelic', 'poison', 'plant_toxin', 'herb', 'leaf', 'remedy']:
        print(f'  {cat}: {Substance.query.filter_by(category=cat).count()}')
    print(f'Total interactions: {Interaction.query.count()}')
    print(f'Total symptoms: {Symptom.query.count()}')
