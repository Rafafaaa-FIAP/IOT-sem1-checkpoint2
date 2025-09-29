// Defina o pino onde o LED está conectado
const int ledPinRed = 13;
const int ledPinGreen = 11;
const int ledPinYellow = 12;

void setup() {
  Serial.begin(9600);
  pinMode(ledPinRed, OUTPUT);
  pinMode(ledPinGreen, OUTPUT);
  pinMode(ledPinYellow, OUTPUT);
  
  digitalWrite(ledPinRed, LOW);
  digitalWrite(ledPinGreen, LOW);
  digitalWrite(ledPinYellow, LOW);
}

void loop() {
  // Verifica se há dados disponíveis para leitura na porta serial
  if (Serial.available() > 0) {
    // Lê o caractere recebido
    char comando = Serial.read();

    if (comando == 'E') {
      digitalWrite(ledPinRed, HIGH);
      digitalWrite(ledPinGreen, LOW);
      digitalWrite(ledPinYellow, LOW);
    }
    else if (comando == 'C') {
      digitalWrite(ledPinRed, LOW);
      digitalWrite(ledPinGreen, LOW);
      digitalWrite(ledPinYellow, HIGH);
    }
    else if (comando == 'D') {
      digitalWrite(ledPinRed, LOW);
      digitalWrite(ledPinGreen, HIGH);
      digitalWrite(ledPinYellow, LOW);
    }
    else {
      digitalWrite(ledPinRed, LOW);
      digitalWrite(ledPinGreen, LOW);
      digitalWrite(ledPinYellow, LOW);
    }
  }
}