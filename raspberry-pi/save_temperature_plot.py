# Import the MQTT library so Python can receive temperature messages.
import paho.mqtt.client as mqtt

# Import matplotlib so Python can create a graph.
import matplotlib.pyplot as plt

# Store the received temperature readings.
temperatures = []

# Store matching reading numbers for the x-axis.
samples = []

# Count how many readings have arrived.
sample_number = 0

# Stop after this many temperature readings.
MAX_SAMPLES = 100


# This function runs when Python connects to the MQTT broker.
def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to MQTT broker.")

    # Listen for the temperature topic published by the ESP32.
    client.subscribe("smartfarm/sensors/temperature")


# This function runs every time a new temperature message arrives.
def on_message(client, userdata, msg):
    global sample_number

    # Convert the MQTT payload from bytes into text.
    message_text = msg.payload.decode()

    # Convert text like "24.38" into a decimal number.
    temperature = float(message_text)

    # Save the temperature.
    temperatures.append(temperature)

    # Save its reading number.
    samples.append(sample_number)

    # Increase the counter for the next reading.
    sample_number += 1

    print(f"Reading {sample_number}/{MAX_SAMPLES}: {temperature:.2f} C")

    # Once enough readings have arrived, stop the MQTT loop.
    if sample_number >= MAX_SAMPLES:
        client.disconnect()


# Create the MQTT client.
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# Tell MQTT which functions handle connections and messages.
client.on_connect = on_connect
client.on_message = on_message

# Use your existing MQTT credentials.
client.username_pw_set("esp32", "919641")

# Connect to Mosquitto running locally on the Raspberry Pi.
client.connect("localhost", 1883)

print("Waiting for temperature readings...")

# Keep receiving MQTT messages until disconnect() is called.
client.loop_forever()


# Create a line graph after all readings have been collected.
plt.plot(samples, temperatures)

# Add labels and a title.
plt.title("DS18B20 Temperature Test")
plt.xlabel("Reading")
plt.ylabel("Temperature (C)")

# Add a grid so changes are easier to see.
plt.grid(True)

# Save the graph as a PNG file instead of opening a window.
plt.savefig("raspberry-pi/temperature_plot.png")

print("Graph saved to raspberry-pi/temperature_plot.png")
