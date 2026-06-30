import json
import os
import matplotlib.pyplot as plt
import numpy as np

# Funzione per caricare i dati da un file JSON
def load_data(file_path):
    with open(file_path, 'r') as json_file:
        return json.load(json_file)

# Funzione per estrarre i dati di interesse dalla nuova struttura JSON
def extract_noise_data(data):
    extracted_data = {}
    for i, entry in enumerate(data["Noise"]):
        epsilon = i * 0.1
        accuracy = entry[1] * 100  # Supponiamo che il secondo valore sia quello di interesse
        extracted_data[str(epsilon)] = accuracy
    return extracted_data

# Carica i dati dai file JSON e li estrae
data = {
    "Full-Precision 2 features Noise": extract_noise_data(load_data('performance/modelloTCPNonQuantizzato2NoiseNew.json')),
    "Full-Precision 6 features Noise": extract_noise_data(load_data('performance/modelloTCPNonQuantizzato6NoiseNew.json')),
    "Full-Precision 8 features Noise": extract_noise_data(load_data('performance/modelloTCPNonQuantizzato8NoiseNew.json')),
    "Quantized 2 features Noise": extract_noise_data(load_data('performance/modelloTCPCompleto2NoiseNew.json')),
    "Quantized 6 features Noise": extract_noise_data(load_data('performance/modelloTCPCompleto6NoiseNew.json')),
    "Quantized 8 features Noise": extract_noise_data(load_data('performance/modelloTCPCompleto8NoiseNew.json'))
}

# Dati degli attacchi Boundary salvati direttamente nello script
boundary_data = {
    "Full-Precision 2 features Boundary": {
        "0.0": 95.8, "0.1111111111111111": 95.8, "0.2222222222222222": 0.6,
        "0.3333333333333333": 0.6, "0.4444444444444444": 0.6, "0.5555555555555556": 0.6,
        "0.6666666666666666": 0.6, "0.7777777777777777": 0.6, "0.8888888888888888": 0.6, "1.0": 0.6
    },
    "Quantized 2 features Boundary": {
        "0.0": 95.8, "0.1111111111111111": 95.8, "0.2222222222222222": 95.8,
        "0.3333333333333333": 0.0, "0.4444444444444444": 0.0, "0.5555555555555556": 0.0,
        "0.6666666666666666": 0.0, "0.7777777777777777": 0.0, "0.8888888888888888": 0.0, "1.0": 0.0
    },
    "Full-Precision 6 features Boundary": {
        "0.0": 99.2, "0.1111111111111111": 86.5, "0.2222222222222222": 32.0,
        "0.3333333333333333": 29.6, "0.4444444444444444": 29.1, "0.5555555555555556": 29.1,
        "0.6666666666666666": 29.1, "0.7777777777777777": 29.1, "0.8888888888888888": 29.1, "1.0": 29.1
    },
    "Quantized 6 features Boundary": {
        "0.0": 98.7, "0.1111111111111111": 90.4, "0.2222222222222222": 90.3,
        "0.3333333333333333": 48.4, "0.4444444444444444": 48.4, "0.5555555555555556": 39.8,
        "0.6666666666666666": 39.7, "0.7777777777777777": 30.8, "0.8888888888888888": 30.5, "1.0": 28.2
    },
    "Full-Precision 8 features Boundary": {
        "0.0": 99.2, "0.1": 84.1, "0.2": 59.6, "0.3": 33.9, "0.4": 32.5, "0.5": 32.3, "0.6": 32.3, "0.7":32.3, "0.8": 32.2, "0.9": 32.2, "1.0":32.1
    },
    "Quantized 8 features Boundary": {
        "0.0": 98.5, "0.1": 93.0, "0.2": 92.8, "0.3":77.8, "0.4": 77.7, "0.5": 77.6, "0.6": 77.5, "0.7":77.4, "0.8":77.2, "0.9": 77.1, "1.0": 75.5
    }
}

# Funzione per troncare i dati di Noise
def truncate_noise_data(data, max_epsilon=1.0):
    truncated_data = {}
    for key, value in data.items():
        if float(key) <= max_epsilon:
            truncated_data[key] = value
    return truncated_data

# Tronca i dati di Noise
for key in data.keys():
    if 'Noise' in key:
        data[key] = truncate_noise_data(data[key])

# Aggiungi i dati di Boundary al dizionario data
data.update(boundary_data)

# Funzione per generare i grafici di comparazione
def plot_comparison(title, key1, key2, key3, key4):
    plt.figure(figsize=(10, 6))
    for key, color, linestyle, marker in zip([key1, key2, key3, key4], ['r', 'b', 'r', 'b'], ['--', '--', '-', '-'], ['o', 'D', 'o', 'D']):
        x = np.array(list(map(float, data[key].keys())))
        y = np.array(list(data[key].values()))
        plt.plot(x, y, marker=marker, linestyle=linestyle, label=key, color=color)
    
    plt.xlabel("Magnitude of Perturbation")
    plt.ylabel("Robust Accuracy (%)")
    plt.ylim(0, 100)  # Imposta i limiti delle ordinate da 0 a 100
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.show()

# Genera i grafici richiesti
plot_comparison("Noise and Boundary Robustness of Quantized and Full-Precision 8-features Networks",
                "Full-Precision 8 features Noise", "Quantized 8 features Noise",
                "Full-Precision 8 features Boundary", "Quantized 8 features Boundary")

plot_comparison("Noise and Boundary Robustness of Quantized and Full-Precision 6-features Networks",
                "Full-Precision 6 features Noise", "Quantized 6 features Noise",
                "Full-Precision 6 features Boundary", "Quantized 6 features Boundary")

plot_comparison("Noise and Boundary Robustness of Quantized and Full-Precision 2-features Networks",
                "Full-Precision 2 features Noise", "Quantized 2 features Noise",
                "Full-Precision 2 features Boundary", "Quantized 2 features Boundary")