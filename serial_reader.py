
import serial
import json
import urllib.request
import time

SERIAL_PORT = "COM3"
BAUD_RATE = 9600

API_URL = "http://127.0.0.1:8000/sensor/update"

print("Starting sensor reader...")

while True:
    try:
        arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)

        print("Arduino connected!")

        while True:
            line = arduino.readline().decode(errors="ignore").strip()

            if line in ["0", "1"]:
                data = {"detected": int(line)}

                request = urllib.request.Request(
                    API_URL,
                    data=json.dumps(data).encode(),
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )

                urllib.request.urlopen(request, timeout=2)

                print("Sensor reading:", line)

    except serial.SerialException:
        print("Arduino disconnected. Retrying in 3 seconds...")
        time.sleep(3)

    except Exception as error:
        print("Error:", error)
        time.sleep(3)
