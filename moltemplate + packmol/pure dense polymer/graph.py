import numpy as np
import matplotlib.pyplot as plt

# 1. Read the LAMMPS text file, ignoring the header rows that start with #
# We also need to skip the rows that indicate the timestep (they have 3 columns instead of 2)
rg_values = []
with open('rg_data.txt', 'r') as f:
    for line in f:
        # Skip comment lines
        if line.startswith('#'):
            continue
        
        parts = line.split()
        # The data rows have exactly 2 columns: [Chain_ID, Rg_Value]
        if len(parts) == 2:
            rg_values.append(float(parts[1]))

# Convert the list to a numpy array
data = np.array(rg_values)

# 2. Plotting the Histogram
plt.figure(figsize=(7, 5))

# Plot a histogram to show the distribution of chain coil sizes
plt.hist(data, bins=20, color='#17becf', edgecolor='black', alpha=0.7)

# Calculate and plot the average Rg
mean_rg = np.mean(data)
plt.axvline(mean_rg, color='red', linestyle='dashed', linewidth=2, label=f'Mean $R_g$ = {mean_rg:.2f} $\AA$')

plt.title('Polymer Chain Conformation: Radius of Gyration ($R_g$)', fontsize=14)
plt.xlabel('Radius of Gyration ($\AA$)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)

plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig('rg_histogram.png', dpi=300)
plt.show()