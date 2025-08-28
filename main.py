import serial
import csv
from datetime import datetime

# ====== CONFIGURE THIS SECTION ======
PORT = 'COM4'       # Change this to your Arduino port (e.g. 'COM4' or '/dev/ttyUSB0' on Linux/Mac)
BAUD_RATE = 9600
CSV_FILENAME = 'test_rrrru.csv'
# ====================================

# Open serial connection
ser = serial.Serial(PORT, BAUD_RATE)

# Open CSV file for writing
with open(CSV_FILENAME, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Timestamp', 'Amplitude', 'Shadow'])  # CSV headers

    print("Logging started. Press Ctrl+C to stop.\n")

    try:
        while True:
            line = ser.readline().decode('utf-8').strip()
            if line:
                try:
                    amplitude, shadow = line.split(",")
                    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    writer.writerow([timestamp, amplitude, shadow])
                    print(f"{timestamp} - Amplitude: {amplitude}, Shadow: {shadow}")
                except ValueError:
                    print(f"Invalid data: {line}")  # For debugging format errors
    except KeyboardInterrupt:
        print("\nLogging stopped. Data saved to", CSV_FILENAME)


