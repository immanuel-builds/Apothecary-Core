import numpy as np

class SimulationService:
    @staticmethod
    def simulate_pharmacokinetics(substance, initial_dose=100, time_range=24, interval=1, age_months=0):
        """
        Modified 1-compartment model with chemical degradation:
        C(t) = (C0 * efficiency) * e^(-kt)
        efficiency = (1 - (degradation_rate * age_months))
        """
        shelf_life = substance.shelf_life or 24.0
        degradation_rate = substance.degradation_rate or 0.01 # 1% per month

        # Calculate degradation effect
        efficiency = max(0.1, 1.0 - (degradation_rate * age_months))
        if age_months > shelf_life:
            # Expired compounds may have increased toxicity or reduced efficacy
            efficiency *= 0.5
            toxicity_multiplier = 1.5
        else:
            toxicity_multiplier = 1.0

        half_life = substance.half_life or 4.0
        k = np.log(2) / half_life

        times = np.arange(0, time_range + interval, interval)
        concentrations = (initial_dose * efficiency) * np.exp(-k * times)

        # Calculate organ load (normalized 0-100)
        toxicity = (substance.toxicity_level or 1) * toxicity_multiplier
        organ_load = (concentrations * toxicity) / 10.0
        organ_load = np.clip(organ_load, 0, 100)

        return {
            'times': times.tolist(),
            'concentrations': concentrations.tolist(),
            'organ_load': organ_load.tolist(),
            'organ': substance.primary_organ
        }

    @staticmethod
    def simulate_scenario(scenarios):
        """
        scenarios: list of dicts {'substance_id': int, 'dose': float, 'time_shift': float}
        """
        from app.models.models import Substance
        results = []
        total_time = 48

        for sc in scenarios:
            substance = Substance.query.get(sc['substance_id'])
            if not substance: continue

            dose = sc.get('dose', 100)
            time_shift = sc.get('time_shift', 0)
            
            half_life = substance.half_life or 4.0
            k = np.log(2) / half_life
            toxicity_factor = substance.toxicity_level or 1.0

            timeline = []
            max_load = 0

            # Calculate for 48 hours
            for t in range(total_time + 1):
                if t < time_shift:
                    conc = 0
                else:
                    conc = dose * np.exp(-k * (t - time_shift))
                
                # Simplified toxicity calc
                organ_load = (conc * toxicity_factor) / 500.0 # Normalize roughly
                max_load = max(max_load, organ_load)
                
                timeline.append({
                    'hour': t,
                    'concentration': conc
                })

            results.append({
                'substance': substance.name,
                'target_organ': substance.primary_organ,
                'toxicity': min(max_load, 1.0),
                'timeline': timeline
            })

        return results
