import numpy as np
import matplotlib.pyplot as plt

# Set Times New Roman as default font for all text
plt.rcParams['font.family'] = 'Times New Roman'

# Load simulation data
sim_data = np.loadtxt('spreading_diameter_vs_time.csv', delimiter=',', skiprows=1)
sim_time_ms = sim_data[:, 0] * 1000  # seconds to milliseconds
sim_diameter_mm = sim_data[:, 1] * 2 * 1000  # meters radius to mm diameter

# Load paper data
paper_data = np.loadtxt('paper_spreading_data.csv', delimiter=',', skiprows=1)
paper_time_ms = paper_data[:, 0]
paper_diameter_mm = paper_data[:, 1]

# Load experimental data
exp_data = np.loadtxt('Experimental_data.csv', delimiter=',', skiprows=1)
exp_time_ms = exp_data[:, 0]
exp_diameter_mm = exp_data[:, 1]

# Interpolate simulation data to match experimental and paper time points
sim_interp_exp = np.interp(exp_time_ms, sim_time_ms, sim_diameter_mm)
sim_interp_paper = np.interp(paper_time_ms, sim_time_ms, sim_diameter_mm)

# Avoid division by zero for percentage MAE calculation
exp_mask = exp_diameter_mm != 0
paper_mask = paper_diameter_mm != 0

# Compute percentage Mean Absolute Error (MAE)
pct_mae_sim_vs_exp = np.mean(np.abs((sim_interp_exp[exp_mask] - exp_diameter_mm[exp_mask]) / exp_diameter_mm[exp_mask])) * 100
pct_mae_sim_vs_paper = np.mean(np.abs((sim_interp_paper[paper_mask] - paper_diameter_mm[paper_mask]) / paper_diameter_mm[paper_mask])) * 100

# Print percentage MAE values
print(f"Percentage MAE (Simulation vs Experimental): {pct_mae_sim_vs_exp:.2f}%")
print(f"Percentage MAE (Simulation vs Vontas et al.): {pct_mae_sim_vs_paper:.2f}%")

# Plotting
fig, ax = plt.subplots(figsize=(8,5))

ax.plot(sim_time_ms, sim_diameter_mm, color='darkred', linestyle='-', label='Dynamic Contact angle model - Kistler')
ax.plot(paper_time_ms, paper_diameter_mm, color='darkgreen', linestyle='-', label='Vontas et al.')
ax.plot(exp_time_ms, exp_diameter_mm, 'o', color='black', label='Experimental Data')

# Set axis labels with bold and size 12
ax.set_xlabel('Time (ms)', fontsize=12, fontweight='bold')
ax.set_ylabel('Spreading Diameter (mm)', fontsize=12, fontweight='bold')

# Make border thicker (spines)
for spine in ax.spines.values():
    spine.set_linewidth(2)

# Title with bold and size 12
ax.set_title('Spreading Diameter vs Time\n' +
             f'%MAE (Sim vs Exp): {pct_mae_sim_vs_exp:.1f}% | %MAE (Sim vs Vontas et al.): {pct_mae_sim_vs_paper:.1f}%', 
             fontsize=12, fontweight='bold')

# Legend with bold font
leg = ax.legend()
for text in leg.get_texts():
    text.set_fontsize(12)
    text.set_fontweight('bold')

# Make tick labels bold and size 12
ax.tick_params(axis='both', which='major', labelsize=12)
for label in (ax.get_xticklabels() + ax.get_yticklabels()):
    label.set_fontweight('bold')

ax.set_xlim(0, 11)
ax.set_ylim(0, 5)
plt.tight_layout()
plt.savefig('comparison_spreading_diameter_pct_mae.png', dpi=300)
plt.show()

