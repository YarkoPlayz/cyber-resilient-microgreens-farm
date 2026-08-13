#csv = module built into python for reading/writing comma-seperated-value files. 

import csv

#os allows python to read enviroment variables from the operating syste,
import os

#datetime = tool access for working with dates/times
#Import the datetime class from datetime module 

from datetime import datetime

#Paho provides the MQTT client that communicates with Mosq. 

import paho.mqtt.client as mqtt

#Read the MQTT user from the OS env. 
MQTT_USERNAME = os.getenv("MQTT_USERNAME")
#Read the MQTT password from the OS env. 
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD")
#This is the MQTT topic our ESP32 publishes temp. readings to.

MQTT_TOPIC = "smartfarm/sensors/temperature"

#This is where the Raspberry Pi will save the persistent sensor log

CSV_FILE = "raspberry-pi/temperature_log.csv"

#function runs auto. when the MQTT client connects succ. to mosq. broker. 

def on_connect(client, userdata, flags, reason_code, properties=None): 

	#Print the broker's connection result so we can confirm the conn. 

	print(f"Connected to MQTT broker. Reason code: {reason_code}")

	#Subscribe to the temp. topic
	#Tells mosquito:
	# "send this python program every message published to this topic."

	client.subscribe(MQTT_TOPIC)

	#print topic so we can verify what the program is listening to. 

	print(f"Subscribed to: {MQTT_TOPIC}")

#func. runs auto. when a new MQTT message arrives on a topic that this client subbed to. 

def on_message (client, userdata, msg):

	#MQTT payloads arrive as bytes
	#decode() coverts bytes into python text

	message_text = msg.payload.decode()

	#conv. text like "24.3" into decimal num.

	temperature_c = float(message_text)

	#get current date/time from Pi. 

	timestamp = datetime.now()

	#convert the datetime object into a readable string

	timestamp_text = timestamp.strftime("%Y-%m-%d %H:%M:%S")

	#oprn csv file in append mode
	#"a" means new rows are added to end instead of replacing old data. 

	with open(CSV_FILE, "a", newline="") as file:

		#create a csv writer connected to the open file. 

		writer = csv.writer(file)

		#write one new row containing the timestamp and temp. 

		writer.writerow([timestamp_text, temperature_c])
#print saved reading so we can watch the log update live

	print(f"{timestamp_text} | {temperature_c:.2f} C")

#create the MQTT client object that will communicate with Mosquitto.

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

#Tell MQTT client which function to run after connection

client.on_connect = on_connect

#Tells MQTT client which func. to run when subscribed message arrives

client.on_message = on_message

client.username_pw_set(MQTT_USERNAME,MQTT_PASSWORD)

#"connect to the broker running on this Raspberry Pi at MQTT port 1883"

client.connect("localhost",1883)

client.loop_forever()
