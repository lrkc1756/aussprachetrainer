import pandas as pd
import matplotlib.pyplot as plt

CSV_FILENAME = 'test_r.csv'

df = pd.read_csv(CSV_FILENAME)
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Amplitude'] = pd.to_numeric(df['Amplitude'], errors='coerce')
df['Shadow'] = pd.to_numeric(df['Shadow'], errors='coerce')
df.dropna(inplace=True)

df['Shadow'] -= 15  # ✅ Add 30 to each Shadow value

plt.figure(figsize=(12, 6))

# Plot lines
plt.plot(df['Timestamp'], df['Amplitude'], label='Amplitude')
plt.plot(df['Timestamp'], df['Shadow'], label='Shadow', alpha=0.7)

# Add optimal R sound zone
plt.axhspan(103, 120, color='green', alpha=0.2, label='Optimal R Sound')
plt.axhspan(0, 102, color='purple', alpha=0.1, label='Not Speaking')

# Labels and formatting
plt.xlabel('Time')
plt.ylabel('Value')
plt.title('Amplitude and Shadow Over Time Marvin R')
plt.legend()
plt.grid(True)
plt.ylim(top=130)
plt.ylim(bottom=0)
plt.tight_layout()

plt.show()


