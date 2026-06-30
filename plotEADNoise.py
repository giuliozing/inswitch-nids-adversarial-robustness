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

# Dati degli attacchi EAD salvati direttamente nello script
EAD_data = {
    "Quantized 2 features EAD": {
        "0.0": 95.8, "0.1": 95.8, "0.2": 95.8, "0.30000000000000004": 95.8,
        "0.4": 95.8, "0.5": 95.8, "0.6000000000000001": 95.8, "0.7000000000000001": 95.8,
        "0.8": 95.8, "0.9": 95.8, "1.0": 95.8
    },
    "Full-Precision 2 features EAD": {
        "0.0": 95.8, "0.1": 95.8, "0.2": 0.2, "0.30000000000000004": 0.2,
        "0.4": 0.2, "0.5": 0.2, "0.6000000000000001": 0.2, "0.7000000000000001": 0.2,
        "0.8": 0.2, "0.9": 0.2, "1.0": 0.2
    },
    "Quantized 6 features EAD": {
        "0.0": 98.7, "0.1": 80.1, "0.2": 77.3, "0.30000000000000004": 77.3,
        "0.4": 77.3, "0.5": 77.3, "0.6000000000000001": 77.3, "0.7000000000000001": 77.3,
        "0.8": 77.3, "0.9": 77.3, "1.0": 77.3
    },
    "Full-Precision 6 features EAD": {
        "0.0": 99.2, "0.1": 77.8, "0.2": 76.9, "0.30000000000000004": 74.2,
        "0.4": 72.8, "0.5": 72.3, "0.6000000000000001": 72.3, "0.7000000000000001": 72.2,
        "0.8": 72.2, "0.9": 72.2, "1.0": 72.2
    },
    "Quantized 8 features EAD": {
        "0.0": 98.5, "0.1": 91.4, "0.2": 90.0, "0.30000000000000004": 88.6,
        "0.4": 88.6, "0.5": 88.6, "0.6000000000000001": 88.6, "0.7000000000000001": 88.6,
        "0.8": 88.6, "0.9": 88.6, "1.0": 88.6
    },
    "Full-Precision 8 features EAD": {
        "0.0": 99.2, "0.1": 84.3, "0.2": 48.8, "0.30000000000000004": 4.7,
        "0.4": 1.7, "0.5": 0.8, "0.6000000000000001": 0.7, "0.7000000000000001": 0.7,
        "0.8": 0.7, "0.9": 0.7, "1.0": 0.7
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

# Aggiungi i dati di EAD al dizionario data
data.update(EAD_data)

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
plot_comparison("Noise and EAD Robustness on Quantized and Full-Precision 8-features Network",
                "Full-Precision 8 features Noise", "Quantized 8 features Noise",
                "Full-Precision 8 features EAD", "Quantized 8 features EAD")

plot_comparison("Noise and EAD Robustness on Quantized and Full-Precision 6-features Network",
                "Full-Precision 6 features Noise", "Quantized 6 features Noise",
                "Full-Precision 6 features EAD", "Quantized 6 features EAD")

plot_comparison("Noise and EAD Robustness on Quantized and Full-Precision 2-features Network",
                "Full-Precision 2 features Noise", "Quantized 2 features Noise",
                "Full-Precision 2 features EAD", "Quantized 2 features EAD")