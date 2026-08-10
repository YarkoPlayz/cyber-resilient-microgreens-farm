#include <WiFi.h>
#include <PubSubClient.h>
#include <OneWire.h>
#include <DallasTemperature.h>

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "WIFI_PASSWORD";

const char* MQTT_BROKER = "192.168.0.160";
const int MQTT_PORT = 1883;

const char* MQTT_USERNAME = "esp32";
const char* MQTT_PASSWORD = "YOUR_MQTT_PASSWORD";

const int ONE_WIRE_BUS = 4;

OneWire oneWire(ONE_WIRE_BUS);
DallasTemperature sensors(&oneWire);

WiFiClient wifiClient;
PubSubClient mqttClient(wifiClient);

void setup() {
  Serial.begin(115200);

  sensors.begin();

  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

  Serial.print("Connecting to Wi-Fi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.println("Connected to Wi-Fi.");

  mqttClient.setServer(MQTT_BROKER, MQTT_PORT);

  Serial.print("Connecting to MQTT broker...");

  if (mqttClient.connect("microgreens-esp32", MQTT_USERNAME, MQTT_PASSWORD)) {
    Serial.println("connected.");
  } else {
    Serial.print("failed. MQTT state = ");
    Serial.println(mqttClient.state());
  }
}

void loop() {
  mqttClient.loop();

  sensors.requestTemperatures();

  float temperatureC = sensors.getTempCByIndex(0);

  Serial.print("Temperature: ");
  Serial.print(temperatureC);
  Serial.println(" C");

  char temperatureString[8];

  dtostrf(temperatureC, 1, 2, temperatureString);

  mqttClient.publish(
    "smartfarm/sensors/temperature",
    temperatureString
  );

  delay(5000);
}