# Early Fatigue Detection Using Hand Grip Tremor Pattern

This project uses hand grip micro-tremor signals to detect early muscle fatigue.  
It is a unique biosignal-based biomedical engineering concept using vibration/micro-movement patterns measured from the hand muscles.

---

## 🎯 Project Objective
To detect early fatigue by analyzing:
- Tremor amplitude
- Tremor frequency shift
- Tremor instability factor

These parameters change when forearm muscle groups begin to fatigue.

---

## 🧪 How It Works
A simple vibration/accelerometer sensor or dynamometer grip sensor captures tremor samples while holding a grip.

Fatigue causes:
- Increased tremor amplitude
- More irregular fluctuations
- Shift in dominant tremor frequency

We compute:
- Standard deviation (instability indicator)
- Frequency peak shift using FFT
- Fatigue Score = combined metric

---

## 📊 Software Steps
1. Load tremor data (CSV)
2. Compute tremor variability
3. Compute frequency peak shift using FFT
4. Combine values into Fatigue Score (0–100)
5. Classify:
   - 0–40 → Normal
   - 40–70 → Mild Fatigue
   - 70–100 → High Fatigue

---

## ▶️ How to Run

