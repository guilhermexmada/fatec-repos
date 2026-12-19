latencias = [100,200,500]
acessos = [500,300,200]

numerador = sum(
    latencia * acesso 
    for latencia, acesso in zip(latencias, acessos)
)

denominador = sum(acessos)
media_ponderada = numerador / denominador

print(media_ponderada)