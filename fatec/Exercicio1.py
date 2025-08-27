import pandas as pd
import numpy as np

nomes = [
    "Ana", "Bruno", "Carla", "Diego", "Eduarda",
    "Felipe", "Gabriela", "Henrique", "Isabela", "João"
]

nota1 = pd.Series([7.5, 8.0, 6.5, 9.0, 5.5, 8.8, 7.2, 6.0, 9.5, 7.8])
nota2 = pd.Series([8.0, 7.5, 6.8, 9.2, 6.0, 9.0, 7.5, 6.3, 9.8, 8.0])

# print(nomes)
# print(nota1)
# print(nota2)

serie_nota2_nan = nota2

indices = [3, 7, 8]

serie_nota2_nan[indices] = np.nan

# print(nomes)
# print(serie_nota2_nan)

serie_nota_fillna2 = serie_nota2_nan.fillna(0)

# print(nomes)
#print(serie_nota_fillna2)

media = (nota1 + serie_nota2_nan) / 2

aprovado_media = media > 6

nomes = pd.Series(nomes)

nomes = nomes[aprovado_media]
nota1 = nota1[aprovado_media]
nota2 = serie_nota2_nan[aprovado_media]
media = media[aprovado_media]

print(f"Aprovados:\n{nomes}\n\nNotas 1:\n{nota1}\n\nNotas 2:\n{nota2}\n\nMédia:\n{media}")