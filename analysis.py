import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("data.csv")

# Basic analysis
print("Average Price:", data['price'].mean())
print("Max Price:", data['price'].max())
print("Min Price:", data['price'].min())

# Bar chart
data.plot(kind='bar')
plt.title("Bar Chart")
plt.show()

# Scatter plot
plt.scatter(data['size'], data['price'])
plt.xlabel("Size")
plt.ylabel("Price")
plt.title("Size vs Price")
plt.show()

# Heatmap
sns.heatmap(data.corr(), annot=True)
plt.title("Heatmap")
plt.show()