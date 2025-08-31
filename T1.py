import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv("StudentsPerformance.csv")
print(df.head())
print(df.info())

x = df["math score"].values
n = len(x)
bins = int(np.sqrt(n))

plt.figure()
plt.hist(x, bins=bins)
plt.title("Math Score Distribution")
plt.xlabel("Score")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("math_score_histogram.png", dpi=200)
plt.show()
