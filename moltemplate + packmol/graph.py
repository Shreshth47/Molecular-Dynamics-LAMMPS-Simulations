import numpy as np
import matplotlib.pyplot as plt

# Load data (Columns: r, g_Na-O, g_Na-Cl, g_Na-C)
data = np.loadtxt('rdf_data.txt', skiprows=2)
r = data[:, 0]
g_Na_O = data[:, 1]
g_Na_Cl = data[:, 2]
g_Na_C = data[:, 3]

plt.figure(figsize=(9, 5))

# Plot all three lines with distinct colors
plt.plot(r, g_Na_O, color='#d62728', linewidth=2, label='Na-O (Solvation Cage)')
plt.plot(r, g_Na_Cl, color='#1f77b4', linewidth=2, label='Na-Cl (Ion Pairing)')
plt.plot(r, g_Na_C, color='gray', linewidth=1.5, linestyle='--', label='Na-C (Backbone)')

plt.title('Competitive Solvation: Partial Radial Distribution Functions', fontsize=14)
plt.xlabel('Distance $r$ ($\AA$)', fontsize=12)
plt.ylabel('g($r$)', fontsize=12)
plt.xlim(1.5, 6.0) # Zoom in on the important peaks

plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('overlaid_rdf.png', dpi=300)
plt.show()