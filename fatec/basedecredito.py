import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

base = pd.read_csv('workspace/fatec')
print('Base Original')
print(base.head())

xrisco = base.iloc[:, 0:4].values
yrisco = base.iloc[:, 4].values

labelHistoria = LabelEncoder()
labelDivida = LabelEncoder()
labelGarantia = LabelEncoder()
labelRenda = LabelEncoder()

xrisco[: ,0] = labelHistoria.fit_transform(xrisco[: ,0])
xrisco[: ,1] = labelDivida.fit_transform(xrisco[: ,1])
xrisco[: ,2] = labelGarantia.fit_transform(xrisco[: ,2])
xrisco[: ,3] = labelRenda.fit_transform(xrisco[: ,3])

print("\nFeatures pos codificação")
print(xrisco)

xTreino, xTeste, yTreino, yTeste = train_test_split(xrisco, yrisco, test_size=0.1, random_state=0)

naiveRisco = GaussianNB()
naiveRisco.fit(xTreino, yTreino)

novoscasos = [[0, 0, 1, 2], [2, 0, 0, 0]]
previsoes = naiveRisco.predict(novoscasos)

print('\nNovos Casos')
for i, caso in enumerate(novoscasos):
    print(f'Caso {i+1}: {caso} => Previsão: {previsoes[i]}')

probabilidades = naiveRisco.predict_proba(novoscasos)
classes = naiveRisco.classes_

print('\nProbabilidades')
for i, caso in enumerate(novoscasos):
    print(f'Caso {i+1}: {caso}')
    for j, classe in enumerate(classes):
        print(f'  Classe {classe}: {probabilidades[i][j]:.2%}')

print('\nMapeamento dos Casos')
print('Historia', list(labelHistoria.classes_))
print('Divida', list(labelDivida.classes_))
print('Garantia', list(labelGarantia.classes_))
print('Renda', list(labelRenda.classes_))