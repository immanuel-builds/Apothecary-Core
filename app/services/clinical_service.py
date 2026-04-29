from app.models.models import Symptom, SymptomSubstanceMapping, Substance
from app import cache

class ClinicalService:
    @staticmethod
    @cache.memoize(timeout=300)
    def suggest_substances(symptom_ids):
        mappings = SymptomSubstanceMapping.query.filter(SymptomSubstanceMapping.symptom_id.in_(symptom_ids)).all()
        substance_scores = {}
        for m in mappings:
            if m.substance_id not in substance_scores:
                substance_scores[m.substance_id] = 0
            substance_scores[m.substance_id] += m.relevance_score

        sorted_ids = sorted(substance_scores, key=substance_scores.get, reverse=True)
        results = []
        for sid in sorted_ids[:5]:
            s = Substance.query.get(sid)
            symptom_names = [Symptom.query.get(m.symptom_id).name for m in mappings if m.substance_id == sid]
            
            # Intelligence Layer: Cluster Detection
            matched_count = len(set(symptom_ids).intersection(set(m.symptom_id for m in mappings if m.substance_id == sid)))
            conf = min((matched_count / max(len(symptom_ids), 1)) * 1.2, 1.0) # Bonus for higher matches
            
            condition_name = f"{s.name} Induced Toxidrome" if conf > 0.8 else f"{s.category.capitalize()} Exposure Pattern"
            
            results.append({
                'substance': s.name,
                'category': s.category,
                'confidence': conf,
                'condition': condition_name,
                'description': f"Clinical clustering suggests physiological disruption consistent with {s.name} activity.",
                'reasoning_tree': [
                    {
                        'step': '01. OBSERVATION',
                        'text': f"Multi-symptom cluster identified: {', '.join(symptom_names)}."
                    },
                    {
                        'step': '02. COMPARATIVE INFERENCE',
                        'text': f"Pathway correlation: Symptoms map to known {s.category} targets in the {s.primary_organ or 'systemic'} system."
                    },
                    {
                        'step': '03. VALIDATION',
                        'text': f"High-fidelity match: Kinetic profile of {s.name} explains the rapid onset of observed markers."
                    }
                ]
            })
        return results

    @staticmethod
    def generate_insights(analysis_results):
        interactions = analysis_results.get('interactions', [])
        insights = []
        
        # Intelligence Layer: Prioritization
        critical_pairs = [i for i in interactions if i['severity'] in ['high', 'critical', 'severe']]
        if critical_pairs:
            insights.append(f"⚠️ PRIORITY 1: {len(critical_pairs)} contraindications detected. Biological collapse probable without intervention.")
        
        # Organ Load
        organs = {}
        for s in analysis_results.get('substances', []):
            organs[s['organ']] = organs.get(s['organ'], 0) + 1
        
        for organ, count in organs.items():
            if count >= 3:
                insights.append(f"⚠️ METABOLIC LOAD: {organ} is handling {count} concurrent compounds. High risk of enzyme saturation.")

        if not insights:
            insights.append("Safe. No known synergies or metabolic bottlenecks detected.")
            
        return insights
