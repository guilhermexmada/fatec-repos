#include<LiquidCrystal.h>

LiquidCrystal lcd(12, 11, 5, 4, 3, 2); // Pinagem do LCD
void setup()
{
  lcd.begin(16, 2); // Inicia o lcd de 16x2
}

void loop()
{
  lcd.clear();                    // Limpa o display
  lcd.setCursor(2, 0);            // 2 = 2 colunas para a direita. 0 = Primeira linha
  lcd.print("Aula IOT");        // Imprime um texto
  lcd.setCursor(2, 1);            // 2 = 2 colunas para a direita. 1 = Segunda linha
  lcd.print("* ETEC *");
  delay(5000);                    // 5 segundos de delay

  lcd.clear();
  lcd.setCursor(3, 0);
  lcd.print("Parabens!");
  delay(5000);
}
```[cite: 1]