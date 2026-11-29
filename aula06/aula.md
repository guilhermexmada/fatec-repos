# Estatística - Aula 06

## Medidas de dispersão

Na aula anterior, aprendemos sobre medidas de tendência central: médias, mediana, moda e outliers.

Medidas de tendência central além da média ajudam a entender que conjuntos de dados com médias iguais não necessariamente são iguais.

```
grupo_a = [10, 10, 10, 10, 10]
grupo_b = [2, 6, 10, 14, 18]

media_a = ( 10 + 10 + 10 + 10 + 10 / 5 ) = (50 / 5) = 10
media_b = (2 + 6 + 10 + 14 + 18) = (50 / 5) = 10
```

Observe os grupos acima: ao calcular a média de cada um, o resultado é o mesmo, mas são grupos estruturalmente diferentes.

Se você analisar do ponto de vista espacial dos dados, o grupo A está inteiramente concentrado no valor 10, enquanto o grupo B possui dados espalhados/dispersos em diferentes valores.

```
grupo_a = (10 <---|-|-|-|-|)
grupo_b = (<---2---6---10---14---18--->)
```

Em A, todos os valores estão colados na média, ou seja, há **dispersão zero**. Em B, os valores estão bem espalhados em relação ao centro, condição conhecida como **dispersão** ou **variabilidade**.

### Dispersão

Dispersão indica o quanto os valores em um conjunto de dados estão afastados uns dos outros ou de uma medida central, normalmente a média.

Baixa dispersão significa um conjunto com dados mais concentrados ao redor da média - mais homogêneos e previsíveis. Alta dispersão significa um conjunto de dados mais variável - mais heterogêneos e imprevisíveis.

```
Tempos de resposta (ms)

Servidor A = {100, 101, 99, 100, 100}
Servidor B = {50, 150, 80, 120, 100}
```

Podemos presumir que o servidor A é mais previsível que B medindo justamente a dispersão. Enquanto A parece mais estável e recomendável para sistemas de alta precisão, B demonstra um comportamento mais instável que podem significar oscilações/gargalos na rede ou instabilidades temporárias.

### Amplitude (A)

**Amplitude** é a medida de dispersão mais simples. Representa *a distância absoluta entre o maior e o menor valor* do conjunto de dados.

```
# fórmula amplitude
A = Xₘₐₓ - Xₘᵢₓ

# exemplo
conjunto = {10, 12, 15, 18, 20}
A = (20 - 10) = 10
```

Em `python`, as funções `max()` e `min()` buscam, respectivamente, o maior e o menor valor em uma lista, facilitando o cálculo da amplitude. Com `pandas`, funções com os mesmos nomes existem para aplicar em Series (geralmente colunas inteiras de planilhas)

```
dados = [10, 12, 15, 18, 20]

# Cálculo da amplitude em Python Puro

amplitude = max(dados) - min(dados)
print("Lista de dados:", dados)
print("Amplitude calculada:", amplitude)

# Resultado esperado: 10

import pandas as pd

valores = [10, 12, 15, 18, 20]
dados = pd.Series(valores)

# Cálculo da amplitude usando os métodos max() e min()

amplitude = dados.max() - dados.min()
print("Series Pandas:\n", dados)
print("Amplitude no Pandas:", amplitude)
```

A limitação da amplitude é que ela ignora os valores intermediários, pois considera apenas os 2 extremos. Isso significa que outliers podem gerar amplitudes gigantescas que não representam fielmente a realidade do conjunto.

```
# exemplo

conjunto_1 = {10, 11, 12, 13, 100}
conjunto_2 = {10, 30, 50, 70, 100}

amp_1 = 90
amp_2 = 90
```

### Variância (σ²)

*Quantifica o afastamento conjunto dos valores em relação à média*.

1 - Calcule a média do conjunto
2 - Calcule a diferença de cada valor individual com a média
3 - Eleve essas diferenças ao quadrado
4 - Calcule a média das diferenças quadradas

Para descobrir a variância, elevamos as diferenças ao quadrado resolvendo o seguinte problema: em qualquer conjunto de dados, a soma das diferenças dos valores com a média é sempre zero (os valores abaixo da média anulam os valores acima da média), mas o zero não significa nada para o conjunto. 

Para evitar que as diferenças se anulem, elevamos cada uma ao quadrado, conseguindo apenas números positivos. Essa prática também penaliza severamente outliers.

```
# fórmula da variância
σ² = ∑(xᵢ - μ)² / n

σ = variância populacional
xᵢ = valores individuais
μ = média aritmética
n = tamanho do conjunto
```

No python, o `numpy` calcula variância populacional por padrão, usando o método `np.var()`. Excelente para computação científica de alta performance.

```
import numpy as np

dados = np.array([8, 10, 12])

# O NumPy calcula por padrão a variância populacional

variancia = np.var(dados)
print("Valores:", dados)
print("Variância (NumPy):", variancia)

# Resultado esperado: 2.6666666666666665
```

Já o `pandas` calcula a variância **amostral** por padrão, ou seja, o método `dados.var()` divide por `n - 1`. Para obter a variância populacional, use o parâmetro `ddof=0`.

```
import pandas as pd

dados = pd.Series([8, 10, 12])

# 1. Variância Amostral (padrão do Pandas - divide por n-1)
var_amostral = dados.var()
print("Variância Amostral:", var_amostral) # Retorna 4.0

# 2. Variância Populacional (divide por N)
var_populacional = dados.var(ddof=0)
print("Variância Populacional:", var_populacional) # Retorna 2.67
```

Enquanto a **variância populacional** representa todos os dados possíveis (divisão por `n`), a variância amostral representa uma parcela/subconjunto dos dados (divisão por `n-1` conhecida como *correção de Bessel* que reduz o viés de subestimação)

### Desvio padrão (σ)

Raiz quadrada da variância. Resolve o problema da unidade de medida da variância (ao quadrado vira unidade original, por exemplo ms² -> ms)

Mede a mesma característica da variância: dispersão, mas em escala diferente.

```
# fórmula desvio padrão
σ = √σ²

# exemplo
σ² = 2.67
σ = √2.67 ≈ 1.63
```

No exemplo acima, imagine que a unidade de medida dos dados fosse "notas". A variância retorna "notas²", que não faz muito sentido. O desvio padrão retorna aproximadamente 1.63 notas, que faz mais sentido na análise da dispersão.

De modo geral, o desvio padrão facilita a comunicação e interpretação dos resultados. 

Imagine uma API com média de tempo de resposta igual a 100 milissegundos. No caso 1, calcula-se um desvio padrão de 2ms, o que significa tempos muito próximos da média, altamente estável. No caso 2, calcula-se um desvio padrão de 40ms, o que significa tempos que oscilam entre muito rápidos e muito lentos.

A média é igual em ambos os casos, mas a experiência do usuário e o SLA no caso 1 são muito melhores.

Em python, a biblioteca `numpy` calcula o desvio padrão populacional com `np.std(dados)`. Já o `pandas` calcula o desvio padrão amostral com `dados.std()`. Use o parâmetro `ddof=0` para obter o desvio populacional no `pandas`.

```
import numpy as np
import pandas as pd

valores = [8, 10, 12]
dados_np = np.array(valores)
dados_pd = pd.Series(valores)

# 1. NumPy (Populacional por padrão)
dp_np = np.std(dados_np)
print("Desvio Padrão NumPy:", dp_np) # 1.63

# 2. Pandas (Amostral por padrão)
dp_pd = dados_pd.std()
print("Desvio Padrão Pandas:", dp_pd) # 2.0
```

Enquanto o **desvio padrão populacional** mede a variabilidade de toda a população de dados (raiz quadrada da variância populacional), o **desvio padrão amostral** estima a dispersão populacional a partir de uma amostra (raiz quadrada da variância amostral).

### Conclusões

Unindo as medidas de tendência central com as de dispersão, podemos descrever o comportamento de conjuntos de dados com mais fidelidade.

| grupo | média | amplitude | variância pop. | desvio padrão pop. |
| --- | --- | --- | --- | --- |
| [10, 10, 10, 10, 10] | 10 | 0 | 0 | 0 |
| [2, 6, 10, 14, 18] | 10 | 16 | 32 | 5.66 |

Considere 2 sistemas A e B e seus respectivos tempos de resposta.

| grupo | média | amplitude | variância pop. | desvio padrão pop. |
| --- | --- | --- | --- | --- |
| [120, 125, 121, 119, 123, 122] | ~121.7 | 6 | ~3.9 | ~1.98 |
| [50, 200, 80, 300, 110, 150] | ~149 | 100 | ~6914 | ~83 |

Note que A é mais previsível: *quase todos os usuários recebem a resposta em aproximadamente 120 ms*, revelando uma infraestrutura saudável e otimizada. Já o sistema B apresenta inconsistência extrema (*Jitter*): *alguns usuários recebem respostas muito rápidas, outros sofrem com lentidão*, indicando picos de carga ou problemas de rede.

Algumas das variáveis que um desenvolvedor pode avaliar durante a análise da dispersão:
- **Latência de rede**: variação na estabilidade da conexão física dos pacotes (*jitter*)
- **Uso de CPU**: processamento de cargas constantes ou com picos violentos de execução
- **Consumo de memória**: detecta vazamentos (*leak*) a partir de uma dispersão constante ou crescente
- **Tempo de execução**: valida algoritmos críticos ou consultas em bancos de dados
- **Requisições por segundo**: dispersão do tráfego de requisições durante um período comercial
- **Taxa de erros**: monitora se falhas ocorrem de forma estável ou em picos de sobrecarga na rede

Todas as métricas de dispersão num único scrip python:

```
import pandas as pd

tempos = pd.Series([
 120, 125, 121, 119, 123, 122
])

print("Média:", tempos.mean())
print("Amplitude:", tempos.max() - tempos.min())

# Nota: var() e std() no Pandas usam ddof=1 (amostra)

print("Variância (Amostral):", tempos.var())
print("Desvio Padrão (Amostral):", tempos.std())
print("Desvio Padrão (Populacional):", tempos.std(ddof=0))
```