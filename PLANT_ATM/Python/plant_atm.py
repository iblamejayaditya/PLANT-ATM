
import serial
import time

# Arduino connection settings
PORT = "COM5"
BAUD_RATE = 9600

print("PLANT ATM - Python Serial Monitor")
print("Connecting to Arduino...")

try:
    arduino = serial.Serial(PORT, BAUD_RATE, timeout=2)
    time.sleep(2)

    print("Arduino connected successfully!")
    print("Waiting for sensor readings...\n")

    while True:
        if arduino.in_waiting:
            reading = arduino.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if reading:
                print("Arduino Data:", reading)

except serial.SerialException as error:
    print("Connection error:", error)
    print("Check the USB cable and COM port.")

except KeyboardInterrupt:
    print("\nPLANT ATM stopped.")

finally:
    if "arduino" in locals() and arduino.is_open:
        arduino.close()
        print("Serial connection closed.")
