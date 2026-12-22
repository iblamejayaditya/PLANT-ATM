
const int sensorPin = A0;

// LED pins
const int redLED1 = 2;
const int greenLED1 = 3;
const int redLED2 = 4;
const int greenLED2 = 5;

// Buzzer pin
const int buzzer = 8;

const int threshold = 600;

void setup() {
  Serial.begin(9600);

  pinMode(redLED1, OUTPUT);
  pinMode(greenLED1, OUTPUT);
  pinMode(redLED2, OUTPUT);
  pinMode(greenLED2, OUTPUT);

  pinMode(buzzer, OUTPUT);
  digitalWrite(buzzer, LOW);

  Serial.println("PLANT ATM AUTOMATIC MODE");
}

void loop() {

  int moisture = analogRead(sensorPin);

  Serial.print("Soil Moisture: ");
  Serial.print(moisture);

  if (moisture > threshold) {

    // DRY SOIL
    digitalWrite(redLED1, HIGH);
    digitalWrite(redLED2, HIGH);

    digitalWrite(greenLED1, LOW);
    digitalWrite(greenLED2, LOW);

    digitalWrite(buzzer, HIGH);

    Serial.println(" | DRY | WATERING REQUIRED");

  } 
  else {

    // MOIST SOIL
    digitalWrite(redLED1, LOW);
    digitalWrite(redLED2, LOW);

    digitalWrite(greenLED1, HIGH);
    digitalWrite(greenLED2, HIGH);

    digitalWrite(buzzer, LOW);

    Serial.println(" | MOIST | WATER NOT REQUIRED");
  }

  delay(1000);
}
