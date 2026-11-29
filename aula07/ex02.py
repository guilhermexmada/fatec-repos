dado = [1, 2, 3 ,4 ,5 , 6]

a = []
b = []
c = []
d = []

for face in dado:
    if face == 3:
        a.append(face)
    if face % 2 == 0:
        b.append(face)
    if face > 4:
        c.append(face)
    if face == 1 or face == 2 or face == 3 or face == 5:
        d.append(face)

prob_a = len(a) / len(dado)
prob_b = len(b) / len(dado)
prob_c = len(c) / len(dado)
prob_d = len(d) / len(dado)

print(f'Probabilidade de obter o número 3: {len(a)}/{len(dado)} ou {prob_a:.2f} ou {(prob_a * 100):.2f}%')
print(f'Probabilidade de obter um númeor par: {len(b)}/{len(dado)} ou {prob_b:.2f} ou {(prob_b * 100):.2f}%')
print(f'Probabilidade de obter um número maior que 4: {len(c)}/{len(dado)} ou {prob_c:.2f} ou {(prob_c * 100):.2f}%')
print(f'Probabilidade de obter um número primo: {len(d)}/{len(dado)} ou {prob_d:.2f} ou {(prob_d * 100):.2f}%')