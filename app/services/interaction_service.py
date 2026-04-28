from app.models.models import Substance, Interaction, MechanismNode
from app import cache

class InteractionService:
    @staticmethod
    @cache.memoize(timeout=600)
    def analyze_multi_drug(substance_ids):
        substances = Substance.query.filter(Substance.id.in_(substance_ids)).all()
        results = []
        overall_risk = 0.0
        reasoning_traces = []

        # Pairwise analysis
        for i in range(len(substances)):
            for j in range(i + 1, len(substances)):
                s1 = substances[i]
                s2 = substances[j]

                # Check for direct interaction in DB
                interaction = Interaction.query.filter(
                    ((Interaction.substance_a_id == s1.id) & (Interaction.substance_b_id == s2.id)) |
                    ((Interaction.substance_a_id == s2.id) & (Interaction.substance_b_id == s1.id))
                ).first()

                if interaction:
                    tags = []
                    if 'CYP' in interaction.mechanism: tags.append('CYP450 Pathway')
                    if s1.primary_organ == 'Liver' or s2.primary_organ == 'Liver': tags.append('Hepatotoxic')
                    if 'synergy' in interaction.description.lower(): tags.append('Synergistic')

                    results.append({
                        'pair': [s1.name, s2.name],
                        'severity': interaction.severity,
                        'risk_score': interaction.risk_score,
                        'description': interaction.description,
                        'mechanism': interaction.mechanism,
                        'type': 'known',
                        'mechanism_tags': tags,
                        'confidence_breakdown': {
                            'base_rule': 0.7,
                            'clinical_match': 0.3
                        }
                    })
                    overall_risk = max(overall_risk, interaction.risk_score)
                    reasoning_traces.append(f"Pair {s1.name} + {s2.name} matched deterministic rule: {interaction.severity}")
                else:
                    # Probabilistic fallback
                    conflict_score = 0.0
                    nodes1 = set(n.node_name for n in s1.mechanism_nodes)
                    nodes2 = set(n.node_name for n in s2.mechanism_nodes)
                    intersect = nodes1.intersection(nodes2)

                    if intersect:
                        conflict_score = 0.5 + (0.1 * len(intersect))
                        tags = ['Metabolic Bottleneck']
                        if any('CYP' in n for n in intersect): tags.append('CYP450 Pathway')
                        
                        results.append({
                            'pair': [s1.name, s2.name],
                            'severity': 'moderate' if conflict_score < 0.7 else 'high',
                            'risk_score': conflict_score,
                            'description': f"Potential conflict detected on shared pathways: {', '.join(intersect)}.",
                            'mechanism': "Metabolic bottleneck or receptor competition.",
                            'type': 'probabilistic',
                            'mechanism_tags': tags,
                            'confidence_breakdown': {
                                'pathway_overlap': 0.6,
                                'organ_match': 0.2 if s1.primary_organ == s2.primary_organ else 0.0
                            }
                        })
                        overall_risk = max(overall_risk, conflict_score)
                        reasoning_traces.append(f"Pathway overlap found between {s1.name} and {s2.name} on {intersect}")
                    elif s1.primary_organ == s2.primary_organ:
                        conflict_score = 0.3
                        results.append({
                            'pair': [s1.name, s2.name],
                            'severity': 'low',
                            'risk_score': conflict_score,
                            'description': f"Organ system load: Both target the {s1.primary_organ}.",
                            'mechanism': "Cumulative physiological stress.",
                            'type': 'probabilistic',
                            'mechanism_tags': [f"{s1.primary_organ} Load"]
                        })
                        overall_risk = max(overall_risk, conflict_score)
                        reasoning_traces.append(f"Shared organ target: {s1.primary_organ}")

        return {
            'overall_risk': min(overall_risk, 1.0),
            'interactions': results,
            'reasoning': reasoning_traces,
            'substances': [{'id': s.id, 'name': s.name, 'organ': s.primary_organ} for s in substances]
        }

    @staticmethod
    def calculate_what_if(base_ids, add_id):
        base_analysis = InteractionService.analyze_multi_drug(base_ids)
        new_analysis = InteractionService.analyze_multi_drug(base_ids + [add_id])
        return {
            'risk_delta': new_analysis['overall_risk'] - base_analysis['overall_risk'],
            'new_interactions': [i for i in new_analysis['interactions'] if i['pair'].count(Substance.query.get(add_id).name) > 0]
        }
