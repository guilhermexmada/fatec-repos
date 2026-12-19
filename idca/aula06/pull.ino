int botao = 12;
int led_vermelho = 10;
int led_verde = 11;

void setup()
{
    pinMode(botao, INPUT_PULLUP);
    pinMode(led_vermelho, OUTPUT);
    pinMode(led_verde, OUTPUT);
}

void loop()
{
    int botaoEstado;
    botaoEstado = digitalRead(botao);

    digitalWrite(led_verde, !botaoEstado);
    digitalWrite(led_vermelho, botaoEstado);
}