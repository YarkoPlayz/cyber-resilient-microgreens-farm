# Import the MQTT client library so this program can receive MQTT messages.
import paho.mqtt.client as mqtt

# Import matplotlib so we can draw a live graph.
import matplotlib.pyplot as plt

# Import deque, which lets us keep only the most recent readings.
from collections import deque

# Store at most the most recent 100 temperature readings.
temperatures = deque(maxlen=100)

# Store matching sample numbers for the x-axis.
samples = deque(maxlen=100)

# Keep track of how many readings have arrived.
sample_number = 0


# This function runs automatically after Python connects to the MQTT broker.
def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to MQTT broker.")

    # Subscribe to the same topic the ESP32 publishes temperature data to.
    client.subscribe("smartfarm/sensors/temperature")


# This function runs automatically whenever a new MQTT message arrives.
def on_message(client, userdata, msg):
    global sample_number

    # Convert the MQTT message from bytes into readable text.
    message_text = msg.payload.decode()

    # Convert the temperature text, such as "24.38", into a decimal number.
    temperature = float(message_text)

    # Add the new reading to our stored data.
    temperatures.append(temperature)

    # Add the current sample number so we can graph readings in order.
    samples.append(sample_number)

    # Increase the sample number for the next reading.
    sample_number += 1

    print(f"Temperature: {temperature:.2f} C")


# Create an MQTT client.
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# Tell the client which functions should handle connections and messages.
client.on_connect = on_connect
client.on_message = on_message

# Use the MQTT username and password you already created.
client.username_pw_set("esp32", "919641")

# Connect to Mosquitto running on this Raspberry Pi.
client.connect("localhost", 1883)

# Start MQTT networking in a background thread.
client.loop_start()

# Turn on matplotlib's interactive mode so the graph can update continuously.
plt.ion()

# Create the graph window.
fig, ax = plt.subplots()

# Keep updating the graph forever.
while True:
    # Remove the previous graph contents.
    ax.clear()

    # Plot all currently stored temperature readings.
    ax.plot(samples, temperatures)

    # Label the graph.
    ax.set_title("Live DS18B20 Temperature")
    ax.set_xlabel("Reading")
    ax.set_ylabel("Temperature (C)")

    # Redraw the graph and wait briefly before updating again.
    plt.pause(1)
