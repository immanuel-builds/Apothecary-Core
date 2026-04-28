from flask import Blueprint, jsonify, request
from app.models.models import Substance, Interaction, Symptom
from app.services.interaction_service import InteractionService
from app.services.simulation_service import SimulationService
from app.services.clinical_service import ClinicalService
from app.utils.auth_utils import role_required
from flask_login import login_required
from app import limiter

api = Blueprint('api', __name__)

@api.route('/substances', methods=['GET'])
def get_substances():
    substances = Substance.query.all()
    return jsonify([{'id': s.id, 'name': s.name, 'category': s.category} for s in substances])

@api.route('/substance/<int:substance_id>', methods=['GET'])
def get_substance(substance_id):
    s = Substance.query.get_or_404(substance_id)
    return jsonify({
        'id': s.id,
        'name': s.name,
        'category': s.category,
        'description': s.description,
        'mechanism': s.mechanism,
        'half_life': s.half_life,
        'toxicity_level': s.toxicity_level,
        'primary_organ': s.primary_organ,
        'bond_energy': s.bond_energy,
        'solubility': s.solubility,
        'molar_mass': s.molar_mass,
        'bioavailability': s.bioavailability
    })

@api.route('/analyze', methods=['POST'])
@login_required
@limiter.limit("30 per minute")
def analyze():
    data = request.json
    substance_ids = data.get('substance_ids', [])
    if not substance_ids:
        return jsonify({'error': 'No substances selected'}), 400

    results = InteractionService.analyze_multi_drug(substance_ids)
    insights = ClinicalService.generate_insights(results)
    results['insights'] = insights

    return jsonify(results)

@api.route('/simulate', methods=['POST'])
@role_required(['student', 'professional'])
@limiter.limit("10 per minute")
def simulate():
    data = request.json
    scenarios = data.get('scenarios', [])
    if not scenarios:
        return jsonify({'error': 'No scenarios provided'}), 400

    results = SimulationService.simulate_scenario(scenarios)
    return jsonify(results)

@api.route('/diagnose', methods=['POST'])
@role_required(['professional'])
@limiter.limit("10 per minute")
def diagnose():
    data = request.json
    symptom_ids = data.get('symptom_ids', [])
    if not symptom_ids:
        return jsonify({'error': 'No symptoms selected'}), 400

    suggestions = ClinicalService.suggest_substances(symptom_ids)
    return jsonify(suggestions)

@api.route('/symptoms', methods=['GET'])
def get_symptoms():
    symptoms = Symptom.query.all()
    return jsonify([{'id': s.id, 'name': s.name} for s in symptoms])

@api.route('/bioscope', methods=['GET'])
def get_bioscope_graph():
    substances = Substance.query.all()
    nodes = []
    links = []
    
    # Add substance nodes
    for s in substances:
        nodes.append({
            'id': f"sub_{s.id}",
            'name': s.name,
            'group': 'drug',
            'category': s.category,
            'toxicity': s.toxicity_level
        })
        
        # Add mechanism nodes and links
        for m in s.mechanism_nodes:
            node_id = f"mech_{m.node_name}"
            # Check if mechanism node already exists (e.g. shared CYP3A4)
            if not any(n['id'] == node_id for n in nodes):
                nodes.append({
                    'id': node_id,
                    'name': m.node_name,
                    'group': m.node_type
                })
            
            links.append({
                'source': f"sub_{s.id}",
                'target': node_id,
                'type': m.effect
            })
            
            # Connect to organ based on toxicity
            if s.primary_organ:
                organ_id = f"org_{s.primary_organ}"
                if not any(n['id'] == organ_id for n in nodes):
                    nodes.append({
                        'id': organ_id,
                        'name': s.primary_organ,
                        'group': 'organ'
                    })
                
                # Link mechanism to organ
                links.append({
                    'source': node_id,
                    'target': organ_id,
                    'type': 'affects'
                })

    return jsonify({'nodes': nodes, 'links': links})

@api.route('/heatmap', methods=['GET'])
def get_heatmap():
    substances = Substance.query.all()
    matrix = []
    names = [s.name for s in substances[:20]] # Limit to 20 for readability
    
    for i, s1 in enumerate(substances[:20]):
        row = []
        for j, s2 in enumerate(substances[:20]):
            if i == j:
                row.append({'risk': 0.0, 'severity': 'none'})
                continue
                
            interaction = Interaction.query.filter(
                ((Interaction.substance_a_id == s1.id) & (Interaction.substance_b_id == s2.id)) |
                ((Interaction.substance_a_id == s2.id) & (Interaction.substance_b_id == s1.id))
            ).first()
            
            if interaction:
                row.append({'risk': interaction.risk_score, 'severity': interaction.severity})
            else:
                # Approximate based on organ overlap
                if s1.primary_organ == s2.primary_organ and s1.primary_organ:
                    row.append({'risk': 0.3, 'severity': 'low'})
                else:
                    row.append({'risk': 0.0, 'severity': 'none'})
        matrix.append(row)
        
    return jsonify({
        'substances': names,
        'matrix': matrix
    })

@api.route('/journal', methods=['GET'])
@login_required
def get_journal():
    from app.models.models import Journal
    from flask_login import current_user
    entries = Journal.query.filter_by(user_id=current_user.id).order_by(Journal.timestamp.desc()).limit(50).all()
    return jsonify([{
        'id': e.id,
        'action_type': e.action_type,
        'details': e.details,
        'timestamp': e.timestamp.isoformat(),
        'tags': e.tags
    } for e in entries])

@api.route('/journal', methods=['POST'])
@login_required
def add_journal_entry():
    from app.models.models import Journal
    from flask_login import current_user
    from app import db
    data = request.json
    entry = Journal(
        user_id=current_user.id,
        action_type=data.get('action_type'),
        details=data.get('details'),
        tags=data.get('tags')
    )
    db.session.add(entry)
    db.session.commit()
    return jsonify({'status': 'success', 'id': entry.id})

@api.route('/recommendations', methods=['GET'])
@login_required
def get_recommendations():
    from app.models.models import Journal, Substance
    from flask_login import current_user
    
    # 1. Gather user interests from Journal
    entries = Journal.query.filter_by(user_id=current_user.id).all()
    interest_counts = {}
    for e in entries:
        if e.tags:
            tags = [t.strip() for t in e.tags.split(',')]
            for t in tags:
                interest_counts[t] = interest_counts.get(t, 0) + 1
                
    # If no history, return trending/default
    if not interest_counts:
        trending = Substance.query.limit(5).all()
        return jsonify([{
            'id': s.id,
            'name': s.name,
            'category': s.category,
            'reason': 'Trending in Pharmacopoeia'
        } for s in trending])
        
    # 2. Score all substances based on tags
    substances = Substance.query.all()
    scored = []
    
    for s in substances:
        score = 0
        reasons = []
        
        # Match by category
        if s.category in interest_counts:
            score += interest_counts[s.category] * 2
            reasons.append(f"Based on your interest in {s.category}s")
            
        # Match by organ target
        if s.primary_organ and s.primary_organ in interest_counts:
            score += interest_counts[s.primary_organ] * 3
            reasons.append(f"Targets the {s.primary_organ}")
            
        if score > 0:
            scored.append({
                'substance': s,
                'score': score,
                'reason': " | ".join(reasons[:2])
            })
            
    # Sort and return top 5
    scored.sort(key=lambda x: x['score'], reverse=True)
    
@api.route('/builder/search', methods=['GET'])
@login_required
def search_pubchem():
    import requests
    query = request.args.get('q')
    if not query:
        return jsonify({'error': 'Query required'}), 400
        
    try:
        # Search PubChem by name
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{query}/property/MolecularWeight,MolecularFormula,IUPACName,XLogP/JSON"
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            props = data.get('PropertyTable', {}).get('Properties', [])[0]
            return jsonify({
                'source': 'PubChem',
                'name': query.capitalize(),
                'molar_mass': props.get('MolecularWeight'),
                'formula': props.get('MolecularFormula'),
                'solubility': f"XLogP: {props.get('XLogP', 'Unknown')}",
                'iupac': props.get('IUPACName')
            })
    except Exception as e:
        pass
        
    # Fallback to local if PubChem fails or not found
    from app.models.models import Substance
    local_match = Substance.query.filter(Substance.name.ilike(f"%{query}%")).first()
    if local_match:
        return jsonify({
            'source': 'Local Archive',
            'name': local_match.name,
            'molar_mass': local_match.molar_mass,
            'category': local_match.category
        })
        
    return jsonify({'error': 'Not found in PubChem or Local Archives'}), 404

@api.route('/builder/save', methods=['POST'])
@login_required
def save_custom_compound():
    from app.models.models import Substance
    from app import db
    data = request.json
    
    # Simple validation
    if not data.get('name') or not data.get('category'):
        return jsonify({'error': 'Name and category required'}), 400
        
    new_sub = Substance(
        name=data.get('name'),
        category=data.get('category'),
        description=data.get('description', 'Custom synthesized compound.'),
        mechanism=data.get('mechanism', 'Unknown mechanism.'),
        molar_mass=data.get('molar_mass'),
        solubility=data.get('solubility'),
        toxicity_level=data.get('toxicity_level', 1)
    )
    db.session.add(new_sub)
    db.session.commit()
    
    return jsonify({'status': 'success', 'id': new_sub.id})
