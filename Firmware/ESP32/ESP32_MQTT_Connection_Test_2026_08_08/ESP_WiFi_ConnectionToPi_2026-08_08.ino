#include <WiFi.h>
#include <PubSubClient.h>

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";

const char* MQTT_BROKER = "192.168.0.160";
const int MQTT_PORT = 1883;

const char* MQTT_USERNAME = "esp32";
const char* MQTT_PASSWORD = "YOUR_MQTT_PASSWORD";

WiFiClient wifiClient;
PubSubClient mqttClient(wifiClient);

void setup() {
  Serial.begin(115200);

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

    mqttClient.publish(
      "smartfarm/esp32/status",
      "ESP32 connected to Raspberry Pi"
    );

    Serial.println("Test MQTT message published.");
  } else {
    Serial.print("failed. MQTT state = ");
    Serial.println(mqttClient.state());
  }
}

void loop() {
  mqttClient.loop();
}