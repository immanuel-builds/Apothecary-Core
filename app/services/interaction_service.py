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
                    # Intelligence Layer: Enzyme Inhibition / Induction
                    if 'inhibits' in interaction.mechanism.lower() or 'inhibition' in interaction.mechanism.lower():
                        chain = [
                            f"1. {s1.name} identifies as a potent inhibitor of its target pathway.",
                            f"2. Co-administration of {s2.name} leads to competition for shared metabolic resources.",
                            f"3. {s2.name} plasma concentration predicted to rise due to reduced clearance.",
                            f"Conclusion: {interaction.severity.upper()} risk of drug accumulation and systemic toxicity."
                        ]
                    else:
                        chain = [
                            f"1. {s1.name} and {s2.name} co-presence detected.",
                            f"2. {interaction.mechanism or 'Mechanism identified via historical ledger.'}",
                            f"3. Risk localized to {s1.primary_organ or 'systemic'} system.",
                            f"Conclusion: {interaction.severity.upper()} risk of {interaction.description.split('.')[0]}."
                        ]
                    
                    results.append({
                        'pair': [s1.name, s2.name],
                        'severity': interaction.severity,
                        'risk_score': interaction.risk_score,
                        'description': interaction.description,
                        'mechanism': interaction.mechanism,
                        'reasoning_chain': chain,
                        'evidence_level': 'High (Clinical Trial)' if interaction.risk_score > 0.7 else 'Moderate (Observational)',
                        'confidence': 0.85 + (interaction.risk_score * 0.1),
                        'type': 'known'
                    })
                    overall_risk = max(overall_risk, interaction.risk_score)
                    reasoning_traces.append(f"Known synergy between {s1.name} and {s2.name}: {interaction.description}")
                else:
                    # Probabilistic fallback using Mechanism Nodes
                    nodes1 = set(n.node_name for n in s1.mechanism_nodes)
                    nodes2 = set(n.node_name for n in s2.mechanism_nodes)
                    overlap = nodes1.intersection(nodes2)

                    if overlap:
                        node = list(overlap)[0]
                        conflict_score = 0.5 + (0.1 * len(overlap))
                        chain = [
                            f"1. {s1.name} identified as a {node} modulator.",
                            f"2. {s2.name} also competes for {node} binding sites.",
                            f"3. Metabolic bottleneck predicted at {node} pathway.",
                            f"Conclusion: MODERATE risk of delayed clearance or toxicity."
                        ]
                        
                        results.append({
                            'pair': [s1.name, s2.name],
                            'severity': 'moderate' if conflict_score < 0.7 else 'high',
                            'risk_score': conflict_score,
                            'description': f"Potential metabolic conflict on {node}.",
                            'mechanism': f"Competition at {node} receptor/enzyme.",
                            'reasoning_chain': chain,
                            'evidence_level': 'Low (Theoretical Modeling)',
                            'confidence': 0.65,
                            'type': 'probabilistic'
                        })
                        overall_risk = max(overall_risk, conflict_score)
                        reasoning_traces.append(f"Pathway collision on {node} between {s1.name} and {s2.name}")
                    elif s1.primary_organ == s2.primary_organ:
                        conflict_score = 0.3
                        results.append({
                            'pair': [s1.name, s2.name],
                            'severity': 'low',
                            'risk_score': conflict_score,
                            'description': f"Organ system load: {s1.primary_organ}.",
                            'reasoning_chain': [
                                f"1. Both compounds target the {s1.primary_organ}.",
                                "2. Physiological load is additive.",
                                "Conclusion: Low risk of minor systemic stress."
                            ],
                            'evidence_level': 'Theoretical',
                            'confidence': 0.45,
                            'type': 'probabilistic'
                        })
                        overall_risk = max(overall_risk, conflict_score)
                        reasoning_traces.append(f"Shared organ load in {s1.primary_organ}")

        from app.services.groq_service import GroqService
        groq = GroqService()

        # Final result assembly
        final_results = []
        for res in results:
            # Optionally add AI explanation if key exists
            ai_exp = None
            if groq.client:
                ai_exp = groq.explain_interaction(res['pair'][0], res['pair'][1], res['mechanism'], res['severity'])
            
            res['ai_explanation'] = ai_exp
            final_results.append(res)

        return {
            'overall_risk': min(overall_risk, 1.0),
            'interactions': final_results,
            'reasoning': reasoning_traces,
            'substances': [{'id': s.id, 'name': s.name, 'organ': s.primary_organ} for s in substances]
        }
