from flask import Flask, jsonify, render_template
import serial
import time

app = Flask(__name__)

# Arduino connection
def get_arduino():
    return serial.Serial('COM9', 9600, timeout=1)

# Load frontend
@app.route('/')
def home():
    return render_template('index.html')

# Read sensor
@app.route('/read')
def read_data():
    try:
        arduino = get_arduino()
        time.sleep(2)

        arduino.reset_input_buffer()

        data = ""
        for i in range(10):
            line = arduino.readline().decode('utf-8').strip()
            print("LINE:", line)

            if line.startswith("Moisture"):
                data = line
                break

        arduino.close()

        if "Moisture" in data and "PH" in data:
            parts = data.split(",")
            moisture = parts[0].split(":")[1]
            ph = parts[1].split(":")[1]
        else:
            moisture = "0"
            ph = "0"

        return jsonify({
            "moisture": moisture,
            "ph": ph
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    print("Starting Flask Server...")
    app.run(debug=True, use_reloader=False)