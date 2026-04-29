from flask import Blueprint, jsonify, request
from app.models.models import Substance, Interaction, Symptom, MechanismNode
from app.services.interaction_service import InteractionService
from app.services.simulation_service import SimulationService
from app.services.clinical_service import ClinicalService
from flask_login import login_required, current_user
from app import limiter
from app.models.models import db

# Register this with url_prefix='/api' in __init__.py
api = Blueprint('api', __name__)

# ─── SUBSTANCES ────────────────────────────────────────────────────────────────

@api.route('/substances', methods=['GET'])
def get_substances():
    substances = Substance.query.order_by(Substance.name).all()
    return jsonify([{'id': s.id, 'name': s.name, 'category': s.category,
                     'primary_organ': s.primary_organ, 'toxicity_level': s.toxicity_level} for s in substances])

@api.route('/substances/search', methods=['GET'])
def search_substances():
    """Live type-ahead search."""
    q = request.args.get('q', '').strip()
    if not q or len(q) < 1:
        return jsonify([])
    results = Substance.query.filter(Substance.name.ilike(f'%{q}%')).order_by(Substance.name).limit(10).all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'category': s.category,
        'primary_organ': s.primary_organ or 'systemic',
        'toxicity_level': s.toxicity_level or 1
    } for s in results])

@api.route('/substance/<int:substance_id>', methods=['GET'])
def get_substance(substance_id):
    s = Substance.query.get_or_404(substance_id)
    nodes = [{'name': n.node_name, 'type': n.node_type, 'effect': n.effect} for n in s.mechanism_nodes]
    return jsonify({
        'id': s.id, 'name': s.name, 'category': s.category,
        'description': s.description, 'mechanism': s.mechanism,
        'half_life': s.half_life, 'toxicity_level': s.toxicity_level,
        'primary_organ': s.primary_organ, 'bond_energy': s.bond_energy,
        'solubility': s.solubility, 'molar_mass': s.molar_mass,
        'bioavailability': s.bioavailability, 'mechanism_nodes': nodes
    })

# ─── INTERACTION ANALYSIS ──────────────────────────────────────────────────────

@api.route('/analyze', methods=['POST'])
@login_required
def analyze():
    data = request.json
    substance_ids = data.get('substance_ids', [])
    if len(substance_ids) < 2:
        return jsonify({'error': 'Select at least two substances'}), 400

    results = InteractionService.analyze_multi_drug(tuple(substance_ids))
    insights = ClinicalService.generate_insights(results)
    results['insights'] = insights

    # Log to journal
    try:
        from app.models.models import Journal
        names = [s['name'] for s in results.get('substances', [])]
        db.session.add(Journal(
            user_id=current_user.id,
            action_type='analysis',
            details=f"Analyzed: {' + '.join(names)}",
            tags=','.join(set(s.get('category','') for s in results.get('substances',[])))
        ))
        db.session.commit()
    except Exception:
        pass

    return jsonify(results)

# ─── SIMULATION ─────────────────────────────────────────────────────────────────

@api.route('/simulate', methods=['POST'])
@login_required
def simulate():
    data = request.json
    scenarios = data.get('scenarios', [])
    if not scenarios:
        return jsonify({'error': 'No scenarios provided'}), 400
    results = SimulationService.simulate_scenario(scenarios)
    return jsonify(results)

# ─── CLINICAL DIAGNOSIS ────────────────────────────────────────────────────────

@api.route('/diagnose', methods=['POST'])
@login_required
def diagnose():
    data = request.json
    symptom_ids = data.get('symptom_ids', [])
    if not symptom_ids:
        return jsonify({'error': 'No symptoms selected'}), 400

    suggestions = ClinicalService.suggest_substances(tuple(symptom_ids))
    if suggestions:
        top = suggestions[0]
        tree = top.get('reasoning_tree', [])
        return jsonify({
            'condition': top.get('condition', 'Unknown Condition'),
            'confidence': top.get('confidence', 0.0),
            'description': top.get('description', ''),
            'suggestions': [{
                'name': s.get('substance'),
                'category': s.get('category'),
                'relevance': s.get('confidence', 0.5)
            } for s in suggestions],
            'reasoning_tree': {
                'observation': {'evidence': [tree[0]['text']] if len(tree) > 0 else []},
                'inference': {'narrative': tree[1]['text'] if len(tree) > 1 else ''},
                'validation': {'mechanism': tree[2]['text'] if len(tree) > 2 else ''},
                'synthesis': {'conclusion': top.get('condition', 'Diagnosis complete')}
            }
        })
    return jsonify({'condition': 'Inconclusive', 'confidence': 0.0, 'suggestions': [], 'reasoning_tree': {}})

# ─── SYMPTOMS ──────────────────────────────────────────────────────────────────

@api.route('/symptoms', methods=['GET'])
def get_symptoms():
    symptoms = Symptom.query.order_by(Symptom.name).all()
    return jsonify([{'id': s.id, 'name': s.name, 'description': s.description} for s in symptoms])

# ─── BIOSCOPE ──────────────────────────────────────────────────────────────────

@api.route('/bioscope', methods=['GET'])
def get_bioscope_graph():
    substance_ids_param = request.args.get('ids', '')
    if substance_ids_param:
        ids = [int(i) for i in substance_ids_param.split(',') if i.isdigit()]
        substances = Substance.query.filter(Substance.id.in_(ids)).all()
    else:
        substances = Substance.query.limit(30).all()

    nodes, links = [], []
    seen_nodes = set()
    for s in substances:
        nid = f"sub_{s.id}"
        nodes.append({'id': nid, 'name': s.name, 'group': 'drug', 'category': s.category, 'toxicity': s.toxicity_level or 1})
        seen_nodes.add(nid)
        for m in s.mechanism_nodes:
            mid = f"mech_{m.node_name}"
            if mid not in seen_nodes:
                nodes.append({'id': mid, 'name': m.node_name, 'group': m.node_type or 'enzyme'})
                seen_nodes.add(mid)
            links.append({'source': nid, 'target': mid, 'type': m.effect})
            if s.primary_organ:
                oid = f"org_{s.primary_organ}"
                if oid not in seen_nodes:
                    nodes.append({'id': oid, 'name': s.primary_organ, 'group': 'organ'})
                    seen_nodes.add(oid)
                links.append({'source': mid, 'target': oid, 'type': 'affects'})
    return jsonify({'nodes': nodes, 'links': links})

@api.route('/journal', methods=['GET'])
@login_required
def get_journal():
    from app.models.models import Journal
    entries = Journal.query.filter_by(user_id=current_user.id).order_by(Journal.timestamp.desc()).all()
    return jsonify([{
        'id': e.id,
        'action_type': e.action_type,
        'details': e.details,
        'timestamp': e.timestamp.isoformat(),
        'tags': e.tags
    } for e in entries])

# ─── HEATMAP ───────────────────────────────────────────────────────────────────

@api.route('/heatmap', methods=['GET'])
def get_heatmap():
    substances = Substance.query.order_by(Substance.name).limit(20).all()
    names = [s.name for s in substances]
    matrix = []
    for s1 in substances:
        row = []
        for s2 in substances:
            if s1.id == s2.id:
                row.append({'risk': 0.0, 'severity': 'none'})
                continue
            interaction = Interaction.query.filter(
                ((Interaction.substance_a_id == s1.id) & (Interaction.substance_b_id == s2.id)) |
                ((Interaction.substance_a_id == s2.id) & (Interaction.substance_b_id == s1.id))
            ).first()
            if interaction:
                row.append({'risk': interaction.risk_score, 'severity': interaction.severity})
            elif s1.primary_organ == s2.primary_organ and s1.primary_organ:
                row.append({'risk': 0.25, 'severity': 'low'})
            else:
                row.append({'risk': 0.0, 'severity': 'none'})
        matrix.append(row)
    return jsonify({'substances': names, 'matrix': matrix})

# ─── RECOMMENDATIONS ────────────────────────────────────────────────────────────

@api.route('/recommendations', methods=['GET'])
@login_required
def get_recommendations():
    from app.models.models import Journal
    entries = Journal.query.filter_by(user_id=current_user.id).all()
    interest_counts = {}
    for e in entries:
        if e.tags:
            for t in [x.strip() for x in e.tags.split(',')]:
                interest_counts[t] = interest_counts.get(t, 0) + 1
    if not interest_counts:
        trending = Substance.query.order_by(Substance.toxicity_level.desc()).limit(5).all()
        return jsonify([{'id': s.id, 'name': s.name, 'category': s.category, 'reason': 'Trending in Pharmacopoeia'} for s in trending])
    substances = Substance.query.all()
    scored = []
    for s in substances:
        score = 0
        reasons = []
        if s.category in interest_counts:
            score += interest_counts[s.category] * 2
            reasons.append(f"Based on interest in {s.category}s")
        if s.primary_organ and s.primary_organ in interest_counts:
            score += interest_counts[s.primary_organ] * 3
            reasons.append(f"Targets the {s.primary_organ}")
        if score > 0:
            scored.append({'id': s.id, 'name': s.name, 'category': s.category, 'reason': ' · '.join(reasons[:2]), 'score': score})
    scored.sort(key=lambda x: x.get('score', 0), reverse=True)
    return jsonify(scored[:6])

# ─── SETTINGS ─────────────────────────────────────────────────────────────────

@api.route('/settings', methods=['GET'])
@login_required
def get_settings():
    import json
    prefs = {}
    if hasattr(current_user, 'preferences') and current_user.preferences:
        try: prefs = json.loads(current_user.preferences)
        except: pass
    return jsonify(prefs)

@api.route('/settings', methods=['POST'])
@login_required
def save_settings():
    import json
    data = request.json
    if hasattr(current_user, 'preferences'):
        current_user.preferences = json.dumps(data)
        db.session.commit()
    return jsonify({'status': 'saved'})

# ─── LEARN ARTICLES ───────────────────────────────────────────────────────────

@api.route('/learn/articles', methods=['GET'])
def get_learn_articles():
    from app.models.models import Scholar
    category = request.args.get('category', '')
    q = request.args.get('q', '').strip().lower()
    sort_by = request.args.get('sort', 'name') # name, toxicity

    articles = []

    # Handle Substances
    if not category or (category != 'scholar'):
        substances = Substance.query
        if category:
            substances = substances.filter_by(category=category)
        if q:
            substances = substances.filter(Substance.name.ilike(f'%{q}%'))
        
        if sort_by == 'toxicity':
            substances = substances.order_by(Substance.toxicity_level.desc())
        else:
            substances = substances.order_by(Substance.name)
            
        substances = substances.limit(100).all()
        for s in substances:
            articles.append({
                'type': 'substance',
                'category': s.category,
                'title': s.name,
                'subtitle': f"{s.category.replace('_',' ').title()} · {s.primary_organ or 'Systemic'} Target",
                'body': s.description or '',
                'mechanism': s.mechanism or '',
                'tags': [s.category, s.primary_organ or 'systemic'],
                'toxicity': s.toxicity_level or 1,
                'id': s.id
            })

    # Handle Scholars
    if not category or category == 'scholar':
        scholars = Scholar.query
        if q:
            scholars = scholars.filter((Scholar.name.ilike(f'%{q}%')) | (Scholar.field.ilike(f'%{q}%')))
        scholars = scholars.limit(50).all()
        for sc in scholars:
            articles.append({
                'type': 'scholar',
                'title': sc.name,
                'subtitle': f"{sc.field} · Era: {sc.era}",
                'body': sc.biography or sc.summary or '',
                'mechanism': sc.contributions or '',
                'tags': [sc.field or '', 'scholar'],
                'id': sc.id
            })

    if sort_by == 'name':
        articles.sort(key=lambda x: x['title'])

    return jsonify(articles)
