import pandas as pd
from numpy import nan as NA

dados = pd.DataFrame([['Ana', 7.5, 8.5],
                      ['Luis', NA, NA],
                      [NA, NA, NA],
                      ['Maria', 6.5, NA]])

dados[3] = NA

dados = dados.dropna(how='all', axis=1)

print(dados)