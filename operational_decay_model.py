"""
Aureum Frontiers: Quantitative Risk Infrastructure
Project: AI Infrastructure Operational Decay Model (AIODM) - Visualization Build
"""

import os
import json
import matplotlib.pyplot as plt
import seaborn as sns

class AIInfrastructureOperationalDecayModel:
    def __init__(self, initial_annual_failure_rate: float, margin_compression_annual: float):
        self.initial_afr = initial_annual_failure_rate
        self.margin_compression = margin_compression_annual

    def simulate_operational_lifecycle(self, target_years: int, output_dir: str = "data") -> dict:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        years_seq = list(range(target_years + 1))
        hardware_rates = []
        blended_deflators = []
        operational_vectors = {}
        
        print("=" * 90)
        print("AUREUM FRONTIERS: AI INFRASTRUCTURE OPERATIONAL DECAY MODEL (AIODM)")
        print("=" * 90)

        for year in years_seq:
            if year <= 3:
                hardware_survival = 1.0 - (self.initial_afr * 0.3 * year)
                revenue_deflator = 1.0 - (self.margin_compression * 0.4 * year)
            else:
                hardware_survival = (1.0 - self.initial_afr) ** (year - 3) * (1.0 - (self.initial_afr * 0.3 * 3))
                revenue_deflator = (1.0 - self.margin_compression) ** (year - 3) * (1.0 - (self.margin_compression * 0.4 * 3))

            blended_factor = hardware_survival * revenue_deflator
            hardware_rates.append(hardware_survival * 100)
            blended_deflators.append(blended_factor)
            operational_vectors[f"Year_{year}"] = round(blended_factor, 4)

        # Matplotlib Plotting Engine
        sns.set_theme(style="whitegrid")
        fig, ax1 = plt.subplots(figsize=(11, 5.5))

        # Primary Axis: Hardware Survival
        color = '#1d3557'
        ax1.set_xlabel('Facility Timeline (Elapsed Years)', fontweight='bold', labelpad=10)
        ax1.set_ylabel('Physical Hardware Survival Rate (%)', color=color, fontweight='bold')
        ax1.plot(years_seq, hardware_rates, color=color, linewidth=2.5, marker='o', label='Hardware Survival Rate (%)')
        ax1.tick_params(axis='y', labelcolor=color)
        ax1.set_ylim(0, 110)

        # Secondary Axis: Blended Economic Utility
        ax2 = ax1.twinx()
        color = '#e63946'
        ax2.set_ylabel('Blended Operational Revenue Deflator', color=color, fontweight='bold')
        ax2.plot(years_seq, blended_deflators, color=color, linewidth=2.5, marker='s', linestyle='--', label='Revenue Deflator Factor')
        ax2.tick_params(axis='y', labelcolor=color)
        ax2.set_ylim(0, 1.1)

        plt.title('AIODM Core: Compounding Physical and Economic Operational Decay', fontsize=12, fontweight='bold', pad=15)
        fig.tight_layout()
        
        chart_filename = f"{output_dir}/aiodm_operational_decay_curve.png"
        plt.savefig(chart_filename, dpi=300)
        plt.close()
        print(f"Operational Chart Generated successfully at: {chart_filename}\n")
        
        return operational_vectors

if __name__ == "__main__":
    simulator = AIInfrastructureOperationalDecayModel(initial_annual_failure_rate=0.09, margin_compression_annual=0.15)
    simulator.simulate_operational_lifecycle(target_years=10)