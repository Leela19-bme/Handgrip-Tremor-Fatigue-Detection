import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load tremor data (acceleration samples)
data = pd.read_csv("tremor_data.csv")
tremor = data["tremor"].values

# ----- Tremor Variability -----
variability = np.std(tremor)

# ----- Frequency Analysis (FFT) -----
fs = 50  # sampling rate (Hz)
N = len(tremor)
freq = np.fft.fftfreq(N, 1/fs)
fft_values = np.abs(np.fft.fft(tremor))

# Find dominant frequency peak
dominant_freq = abs(freq[np.argmax(fft_values[1:])])

# Frequency shift (fatigue signature)
freq_shift = abs(dominant_freq - 8)   # 8 Hz baseline physiological tremor

# ----- Fatigue Score (0–100) -----
var_factor = min(variability * 80, 100)
freq_factor = min(freq_shift * 10, 100)

fatigue_score = (0.6 * var_factor) + (0.4 * freq_factor)
fatigue_score = min(max(fatigue_score, 0), 100)

# ----- Fatigue Classification -----
if fatigue_score < 40:
    status = "Normal"
elif fatigue_score < 70:
    status = "Mild Fatigue"
else:
    status = "High Fatigue"

# ----- Results -----
print("Tremor Variability:", round(variability, 3))
print("Frequency Shift:", round(freq_shift, 3), "Hz")
print("Fatigue Score:", round(fatigue_score, 2))
print("Status:", status)

# ----- Plot -----
plt.plot(tremor)
plt.title("Tremor Signal")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.show()
