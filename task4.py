import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

df = pd.read_csv("marketing_AB.csv")

df["converted"] = df["converted"].astype(int)

conversion = df.groupby("test group")["converted"].mean()

print("Conversion Rate")
print(conversion)

control = df[df["test group"] == "psa"]["converted"]
test = df[df["test group"] == "ad"]["converted"]

t_stat, p_value = ttest_ind(test, control)

print("\nT-Test Result")
print("T-statistic:", t_stat)
print("P-value:", p_value)

if p_value < 0.05:
    print("Reject Null Hypothesis")
else:
    print("Fail to Reject Null Hypothesis")

conversion.plot(kind="bar")
plt.show()