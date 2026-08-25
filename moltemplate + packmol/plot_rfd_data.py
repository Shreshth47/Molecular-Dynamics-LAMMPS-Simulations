import numpy as np
import matplotlib.pyplot as plt

# 1. Load the OVITO data
data = np.loadtxt('rdf_data_400K.txt', skiprows=2)

# Column 0 is the Distance (r)
radius = data[:, 0]

# Column 8 is the O-Na coordination data based on your text file
o_na_rdf = data[:, 8] 

# 2. Plot the data
plt.figure(figsize=(8, 5))
plt.plot(radius, o_na_rdf, color='brown', linewidth=2, label='Na-O Coordination')

plt.title('Radial Distribution Function: Na-O Pair')
plt.xlabel('Distance $r$ ($\AA$)')
plt.ylabel('$g(r)$')
plt.xlim(1.5, 6.0)  # Zoom in on the important area
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

plt.show()