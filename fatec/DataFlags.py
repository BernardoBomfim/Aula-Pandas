# Quiz 1 
# 1 - A, B
# 2 - B
# 3 - D
# 4 - A
# 5 - C

# Quiz 2 
# 1 - D
# 2 - D
# 3 - D
# 4 - D
# 5 - C

# Quiz 3
# 1 - D
# 2 - B
# 3 - A
# 4 - D
# 5 - A

# Quiz 4 
# 1 - B
# 2 - A
# 3 - B
# 4 - C
# 5 - C

import pandas as pd
import matplotlib.pyplot as plt 

arquivo = '...\Ubuntu\home\bomfi\workspace\Database\flags.csv'

df = pd.read_csv(arquivo)

ate_300 = df[df['area'] <= 300]
de_301_a_500 = df[(df['area'] > 300) & (df['area'] <= 500)]
de_501_a_700 = df[(df['area'] > 500) & (df['area'] <= 700)]
maior_700 = df[df['area'] > 700]

quantidade_paises_area = [len(ate_300['name']), len(de_301_a_500['name']), len(de_501_a_700['name']), len(maior_700['name'])]

print('Paises ate 300:', ate_300.describe())
print('Paises de 301 a 500:', de_301_a_500.describe())
print('Paises de 501 a 700:', de_501_a_700.describe())
print('Paises maiores que 700:', maior_700.describe())

fig1, ax1 = plt.subplots()
ax1.bar(['0-300', '301-500', '501-700', '700+'], quantidade_paises_area, autopct='%1.1f%%', startangle=90)
ax1.set_ylabel('Quantidade de Países')
ax1.set_title('Distribuição de Países por Área')
plt.title('Distribuição de Países por Área')
plt.show()
