import pandas as pd
import matplotlib.pyplot as plt

linguagens = ['Python', 'Java', 'Python', 'JavaScript', 'Python', 'C#', 
'Java', 'Python', 'C#', 'Python']

series = pd.Series(linguagens)

freq_absoluta = series.value_counts().sort_index()

freq_relativa = series.value_counts(normalize=True) * 100

moda = series.mode

print(f'Frequência absoluta: \n{freq_absoluta}')
print(f'Frequência absoluta: \n{freq_relativa}%')

freq_absoluta.plot(kind='bar')
plt.ylabel('')
plt.title('Preferências das linguagens')
plt.show()