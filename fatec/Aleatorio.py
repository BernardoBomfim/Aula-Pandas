import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(6,3))

print(df)

print()

df.iloc[:4,1] = np.nan
df.iloc[:2,2] = np.nan

print(df)

#dfnan = df.dropna(thresh=2)

#print(dfnan)

df0 = df.fillna(0)

print(df0)