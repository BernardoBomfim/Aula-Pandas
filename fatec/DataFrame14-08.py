# Exercicio 1

# import pandas as pd

# cidades = pd.read_excel(r'../Database/capitais.xlsx')
# print(cidades)

# import pandas as pd

# df = pd.read_csv("../Database/flags.csv")

# mask = (
#     (df['green'] == 1) &
#     (df['blue'] == 1) &
#     (df['gold'] == 1) &
#     (df['white'] == 1)
# )

# paises = df.loc[mask, 'name']

# print(paises)

# gráfico de barras

# import pandas as pd
# import matplotlib.pyplot as plt
# df = pd.DataFrame([70, 25, 50],
# index=["teatro", "escultura", "pintura"])

# print(df)

# barras = df.plot(kind='bar', legend=False)
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt
# df = pd.DataFrame({"mulheres": [40, 10, 30], "homens": [30, 15, 20]},
# index=["teatro", "escultura", "pintura"])

# print(df)

# barras = df.plot(kind='bar', legend=False, color=['pink', 'lightblue'])
# plt.show()

# Histograma

# import pandas as pd
# import matplotlib.pyplot as plt
# df = pd.DataFrame({"Tempo": [4,5,1,7,7,8,6,6,5,2,5,7,1,6,3,4,8,5,7,4,6,3,6,2,6,8]})

# print(df)
# histograma = df.plot(kind='hist', bins=3)
# plt.show()

#outliers

# import pandas as pd
# import matplotlib.pyplot as plt
# df = pd.DataFrame({"Tempo": [4,5,1,7,7,8,6,6,5,2,5,7,1,6,3,4,8,5,7,4,6,3,6,2,6,8]})
# print(df)
# boxplot = df.boxplot(column=["Tempo"], showmeans=True)

# plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

nomes = [
    "Ana", "Bruno", "Carla", "Diego", "Eduarda",
    "Felipe", "Gabriela", "Henrique", "Isabela", "João"
]

nota1 = pd.Series([7.5, 8.0, 6.5, 9.0, 5.5, 8.8, 7.2, 6.0, 9.5, 7.8], name='Nota 1')
nota2 = pd.Series([8.0, 7.5, 6.8, 9.2, 6.0, 9.0, 7.5, 6.3, 9.8, 8.0], name='Nota 2')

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

media = (nota1 + serie_nota_fillna2) / 2

# aprovado_media = media > 6

nomes = pd.Series(nomes, name='Nome')

# nomes = nomes[aprovado_media]
# nota1 = nota1[aprovado_media]
# nota2 = serie_nota2_nan[aprovado_media]
# media = media[aprovado_media]

# print(f"Aprovados:\n{nomes}\n\nNotas 1:\n{nota1}\n\nNotas 2:\n{nota2}\n\nMédia:\n{media}")

df = pd.DataFrame({
    'Nome': nomes,
    'Nota 1': nota1,
    'Nota 2': serie_nota_fillna2,
    'Média': media
})

barras = df.plot(kind='bar', legend=False)
plt.show()