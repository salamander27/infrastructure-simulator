"""
Aureum Frontiers: Quantitative Risk Infrastructure
Project: AI Infrastructure Operational Decay Model (AIODM)
Description: Simulates hardware failure distributions (AFR) and inference token 
             revenue compression vectors to generate an operational deflator.
"""

import json

class AIInfrastructureOperationalDecayModel:
    def __init__(self, initial_annual_failure_rate: float, margin_compression_annual: float):
        self.initial_afr = initial_annual_failure_rate  # e.g., 0.09 = 9% annual hardware failure rate
        self.margin_compression = margin_compression_annual  # e.g., 0.15 = 15% drop in compute value per year

    def simulate_operational_lifecycle(self, target_years: int) -> dict:
        """Computes the compounding degradation of infrastructure performance capacity."""
        print("=" * 90)
        print("AUREUM FRONTIERS: AI INFRASTRUCTURE OPERATIONAL DECAY MODEL (AIODM)")
        print("=" * 90)
        print(f"{'OPERATIONAL TIMELINE':<25}{'HARDWARE SURVIVAL RATE':<28}{'REVENUE DEFLATOR FACTOR'}")
        print("-" * 90)

        operational_vectors = {}
        
        for year in range(target_years + 1):
            if year <= 3:
                # Early lifecycle parameters stabilized by warranties and initial demand margins
                hardware_survival = 1.0 - (self.initial_afr * 0.3 * year)
                revenue_deflator = 1.0 - (self.margin_compression * 0.4 * year)
            else:
                # Post Month-36: Exponential acceleration of technical obsolescence & silicon fatigue
                hardware_survival = (1.0 - self.initial_afr) ** (year - 3) * (1.0 - (self.initial_afr * 0.3 * 3))
                revenue_deflator = (1.0 - self.margin_compression) ** (year - 3) * (1.0 - (self.margin_compression * 0.4 * 3))

            # The Operational Deflator balances physical capacity against fiscal value erosion
            blended_deflator_factor = hardware_survival * revenue_deflator
            operational_vectors[f"Year_{year}"] = round(blended_deflator_factor, 4)

            print(f"Year {year:<20}"
                  f"{hardware_survival * 100:<27.2f}%"
                  f"{blended_deflator_factor:.4f}")

        print("-" * 90)
        return operational_vectors

if __name__ == "__main__":
    # Institutional parameters: 9% observed infrastructure failure rate under 24/7 high-density thermal loads,
    # compounded by a structural 15% annual optimization compression in market token generation pricing.
    simulator = AIInfrastructureOperationalDecayModel(
        initial_annual_failure_rate=0.09,
        margin_compression_annual=0.15
    )
    vectors = simulator.simulate_operational_lifecycle(target_years=10)
    
    # Optional: Save locally to feed into your central automation layer if required later
    with open("operational_deflator_output.json", "w") as f:
        json.dump(vectors, f, indent=2)