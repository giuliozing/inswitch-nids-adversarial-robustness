import json
import os
import numpy as np
import matplotlib.pyplot as plt

# Load Boundary Attack data
with open('performance/boundaryAttack.json', 'r') as f:
    boundary_data = json.load(f)

boundary_non_quantized = list(boundary_data['Boundary 8 Non Quantizzato'].values())
boundary_full = list(boundary_data['Boundary 8 Completo'].values())

# Load Noise data
noise_folder = 'performance/noiseAssessment'
noise_files = [f for f in os.listdir(noise_folder) if f.endswith('.json')]

noise_non_quantized = []
noise_full = []

for file in noise_files:
    with open(os.path.join(noise_folder, file), 'r') as f:
        print(f'Loading {file}')
        noise_data = json.load(f)
        if 'Completo' in file:
            noise_full.append([item[1] * 100 for item in noise_data['Noise'][:11]])  # Considera solo i primi 11 valori e moltiplica per 100
        else:
            noise_non_quantized.append([item[1] * 100 for item in noise_data['Noise'][:11]])  # Considera solo i primi 11 valori e moltiplica per 100

# Calculate noise statistics
def calculate_noise_stats(noise_data):
    noise_data = np.array(noise_data)
    noise_mean = np.mean(noise_data, axis=0)
    return noise_mean

noise_non_quantized_mean = calculate_noise_stats(noise_non_quantized)
noise_full_mean = calculate_noise_stats(noise_full)

# Plotting
x = range(11)

plt.figure(figsize=(10, 6))

# Plot Boundary Attack data
plt.plot(x, boundary_non_quantized[:11], 'ro-', label='Boundary Full-Precision', linewidth=4, markersize=15)
plt.plot(x, boundary_full[:11], 'bD-', label='Boundary Quantized', linewidth=4, markersize=15)

# Plot Noise data
plt.plot(x, noise_non_quantized_mean, 'r--o', label='Noise Mean Full-Precision', linewidth=4, markersize=15)
plt.plot(x, noise_full_mean, 'b--D', label='Noise Mean Quantized', linewidth=4, markersize=15)

plt.title('Robustness to Boundary Attack', fontsize=26)
plt.xlabel('Magnitude of Perturbation', fontsize=24)
plt.ylabel('Accuracy (%)', fontsize=24)
plt.ylim(0, 100)
plt.xticks(ticks=range(11), labels=[f'{i * 0.1:.1f}' for i in range(11)], fontsize=20)
plt.yticks(fontsize=20)
plt.legend(fontsize=24)
plt.grid(True)
plt.gca().xaxis.set_major_locator(plt.MultipleLocator(2))
plt.show()