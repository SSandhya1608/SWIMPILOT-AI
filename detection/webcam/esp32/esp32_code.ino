// SWIMPILOT AI - ESP32 Alert System

#define ALERT_PIN 2

void setup() {
  Serial.begin(115200);

  pinMode(ALERT_PIN, OUTPUT);
  digitalWrite(ALERT_PIN, LOW);

  Serial.println("SWIMPILOT AI Started");
}

void loop() {

  // Waiting for an emergency alert signal

  if (Serial.available() > 0) {

    char alert = Serial.read();

    if (alert == '1') {
      digitalWrite(ALERT_PIN, HIGH);
      Serial.println("WARNING: Possible Emergency!");
    }

    else if (alert == '0') {
      digitalWrite(ALERT_PIN, LOW);
      Serial.println("Monitoring Normal");
    }
  }
}
