import os
import numpy as np
import re

# Path to isosurfaces directory
iso_dir = "postProcessing/isosurfaces"

# Output CSV file
output_file = "spreading_diameter_vs_time.csv"

# Store results
results = []

# Helper function to sort time directories numerically
def natural_sort(l):
    convert = lambda text: float(text) if re.match(r'^-?\d+(?:\.\d+)?$', text) else text
    return sorted(l, key=lambda x: convert(x))

# Loop over all time folders
for time_dir in natural_sort(os.listdir(iso_dir)):
    full_path = os.path.join(iso_dir, time_dir, "U_constantIso.raw")

    if not os.path.isfile(full_path):
        continue

    try:
        data = np.loadtxt(full_path)

        # Columns: x y z ... (we only care about x)
        x_coords = data[:, 0]

        x_min = np.min(x_coords)
        x_max = np.max(x_coords)
        diameter = x_max - x_min

        results.append((float(time_dir), diameter))

    except Exception as e:
        print(f"Error reading {full_path}: {e}")

# Sort results by time
results.sort()

# Save to CSV
np.savetxt(output_file, results, delimiter=',', header="time,spreading_diameter", comments='')

print(f"Saved: {output_file}")
