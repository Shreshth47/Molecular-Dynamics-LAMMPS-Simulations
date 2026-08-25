import matplotlib.pyplot as plt
import numpy as np

# 1. Bypass OVITO and read the LAMMPS trajectory file directly
target_atom_id = '1760'
x, y, z = [], [], []

print("Scanning LAMMPS trajectory file for Atom 1760... (This might take a few seconds)")

try:
    with open('transport.lammpstrj', 'r') as f:
        for line in f:
            parts = line.split()
            # LAMMPS dump format: id type element x y z (6 columns)
            # We look for the exact line where the ID matches our target
            if len(parts) == 6 and parts[0] == target_atom_id:
                x.append(float(parts[3])) # X coordinate
                y.append(float(parts[4])) # Y coordinate
                z.append(float(parts[5])) # Z coordinate
except FileNotFoundError:
    print("Error: Could not find 'transport.lammpstrj'. Make sure it's in the same folder!")
    exit()

if len(x) == 0:
    print(f"Error: Could not find any data for Atom {target_atom_id}.")
    exit()

print(f"Success! Extracted {len(x)} frames of data. Generating plot...")

# 2. Build the 3D Plot
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the trajectory line
ax.plot(x, y, z, color='#ff7f0e', linewidth=1.5, alpha=0.6, label='Ion Trajectory')

# Plot the start and end points
ax.scatter(x[0], y[0], z[0], color='#2ca02c', s=100, zorder=5, label='Start (0 ps)')
ax.scatter(x[-1], y[-1], z[-1], color='#d62728', s=100, zorder=5, label='End (500 ps)')

# Formatting
ax.set_title('3D Trajectory of a Solvated Na⁺ Ion (400 K)', fontsize=14, fontweight='bold')
ax.set_xlabel('X Position ($\AA$)', fontsize=12, labelpad=10)
ax.set_ylabel('Y Position ($\AA$)', fontsize=12, labelpad=10)
ax.set_zlabel('Z Position ($\AA$)', fontsize=12, labelpad=10)

# Adjust the viewing angle
ax.view_init(elev=20, azim=45)

plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('3d_spaghetti_plot.png', dpi=300)
plt.show()