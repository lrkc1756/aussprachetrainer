import pandas as pd
import matplotlib.pyplot as plt

# === File Configuration ===
CSV_FILENAME = 'louis_m_u.csv'

# === Load & Clean Data ===
df = pd.read_csv(CSV_FILENAME)
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Amplitude'] = pd.to_numeric(df['Amplitude'], errors='coerce')
df['Shadow'] = pd.to_numeric(df['Shadow'], errors='coerce')
df.dropna(inplace=True)

# === Normalize Shadow to Start from 0 ===
df['Amplitude'] = df['Amplitude'] - df['Shadow'].min()
df['Shadow'] = df['Shadow'] - df['Shadow'].min() -3

# === Plotting ===
plt.figure(figsize=(12, 6))

#plt.plot(df['Timestamp'], df['Amplitude'], label='Amplitude')
plt.plot(df['Timestamp'], df['Shadow'], label='Shadow (zeroed)', alpha=0.7, color='orange')

# Optional Zones (adjust if needed)
plt.axhspan(15, 25, color='green', alpha=0.2, label='Optimal Ü')
plt.axhspan(0, 12, color='purple', alpha=0.1, label='Not Speaking')

# Labels and Styling
plt.xlabel('Time')
plt.ylabel('Value')
plt.title('Louis Ü - Mouth Opening')
plt.legend()
plt.grid(True)
plt.ylim(0, 30)
plt.tight_layout()

# Show Plot
plt.show()
