const int RGB_LED_PIN = 38;

void setup() {
}

void loop() {
  rgbLedWrite(RGB_LED_PIN, 0, 20, 0);  // Green
  delay(1000);

  rgbLedWrite(RGB_LED_PIN, 20, 0, 0);  // Red
  delay(1000);

  rgbLedWrite(RGB_LED_PIN, 0, 0, 20);  // Blue
  delay(1000);

  rgbLedWrite(RGB_LED_PIN, 20, 0, 20);   // Purple
  delay(1000);

  rgbLedWrite(RGB_LED_PIN, 20, 20, 20); // White
  delay(5000);
}