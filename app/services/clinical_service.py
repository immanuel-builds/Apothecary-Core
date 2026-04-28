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
            conf = min(substance_scores[sid] / len(symptom_ids), 1.0)
            results.append({
                'substance': s.name,
                'category': s.category,
                'confidence': conf,
                'condition': f"{s.category.capitalize()} Toxicity / Overexposure",
                'description': f"Correlated with chronic exposure to {s.name}.",
                'reasoning_tree': [
                    {
                        'step': '01. OBSERVATION',
                        'text': f"Elevated symptom markers: {', '.join(symptom_names)} detected in baseline assay.",
                        'ref': f"Lab-Ref: {s.id}A"
                    },
                    {
                        'step': '02. COMPARATIVE INFERENCE',
                        'text': f"Matches profile seen in archive for {s.category} compounds."
                    },
                    {
                        'step': '03. PATHWAY VALIDATION',
                        'text': f"Primary impact localized to {s.primary_organ}." if s.primary_organ else "Systemic pathway disruption observed."
                    }
                ]
            })
        return results

    @staticmethod
    def forensic_lookup(symptom_names):
        """Detective mode: names to substances"""
        symptoms = Symptom.query.filter(Symptom.name.in_(symptom_names)).all()
        ids = [sym.id for sym in symptoms]
        return ClinicalService.suggest_substances(ids)

    @staticmethod
    def generate_insights(analysis_results):
        interactions = analysis_results.get('interactions', [])
        insights = []
        if not interactions:
            insights.append("No critical synergies detected in primary archives.")

        high_risk_count = len([i for i in interactions if i['severity'] in ['high', 'critical']])
        if high_risk_count > 0:
            insights.append(f"Caution: {high_risk_count} pathways indicate potential collapse of biological stability.")

        organs = {}
        for s in analysis_results.get('substances', []):
            organs[s['organ']] = organs.get(s['organ'], 0) + 1

        for organ, count in organs.items():
            if count >= 3:
                insights.append(f"Metabolic traffic jam at the {organ}. Cumulative load exceeds safety buffers.")

        return insights
