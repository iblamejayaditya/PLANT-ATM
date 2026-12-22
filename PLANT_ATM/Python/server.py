
from flask import Flask, jsonify, send_from_directory
import serial
import threading
import time
import re
import os

app = Flask(__name__)

PORT = "COM5"
BAUD_RATE = 9600

DASHBOARD_FOLDER = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "Dashboard")
)

latest_data = {
    "moisture": 0,
    "status": "WAITING"
}


def read_arduino():
    global latest_data

    while True:
        try:
            print("Connecting to Arduino...")

            arduino = serial.Serial(
                PORT,
                BAUD_RATE,
                timeout=2
            )

            time.sleep(2)
            print("Arduino connected successfully!")

            while True:
                line = arduino.readline().decode(
                    "utf-8",
                    errors="ignore"
                ).strip()

                match = re.search(
                    r"Soil Moisture(?: Raw)?:\s*(\d+)",
                    line
                )

                if match:
                    value = int(match.group(1))

                    if "DRY" in line:
                        status = "DRY"

                    elif "MOIST" in line:
                        status = "MOIST"

                    else:
                        status = "UNKNOWN"

                    latest_data = {
                        "moisture": value,
                        "status": status
                    }

                    print(latest_data)

        except serial.SerialException as error:
            print("Arduino connection error:", error)
            print("Retrying in 3 seconds...")
            time.sleep(3)

        except Exception as error:
            print("Error:", error)
            time.sleep(3)


@app.route("/")
def dashboard():
    return send_from_directory(
        DASHBOARD_FOLDER,
        "index.html"
    )


@app.route("/sensor")
def sensor():
    return jsonify(latest_data)


if __name__ == "__main__":

    threading.Thread(
        target=read_arduino,
        daemon=True
    ).start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
