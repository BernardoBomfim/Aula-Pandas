import pandas as pd
import numpy as np

notas = pd.Series(np.random.randint(-5, 15, 20))

notas[(notas < 0)] = 0

notas[(notas > 10)] = 10

print(notas)