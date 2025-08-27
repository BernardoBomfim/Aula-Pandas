import pandas as pd
import numpy as np

idades = pd.Series([12, 15, 18, -99, 25, 30, 35, 40, -99, -99])

idades = idades.replace(-99, np.nan)
print(idades)