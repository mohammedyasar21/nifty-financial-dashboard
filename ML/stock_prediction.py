import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("data/clean/profitandloss_clean.csv")

# Keep only yearly rows
df = df[df["year"].str.contains("Mar")]

# Convert year into number
df["year_num"] = df["year"].str.extract(r'(\d{4})').astype(int)

# Select one company
company_df = df[df["company_id"] == "TCS"]
# Features and target
X = company_df[["year_num"]]
y = company_df["sales"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Future years
future_years = pd.DataFrame({
    "year_num": [2025, 2026, 2027]
})

# Predictions
predictions = model.predict(future_years)

# Print predictions
for year, value in zip(future_years["year_num"], predictions):
    print(f"{year} Predicted Sales: {value:.2f}")

# Plot graph
plt.plot(company_df["year_num"], company_df["sales"], marker="o")

plt.plot(future_years["year_num"], predictions, marker="x")

plt.xlabel("Year")
plt.ylabel("Sales")
plt.title("Sales Prediction")

plt.show()
import matplotlib.pyplot as plt

plt.scatter(X, y)

future_years = [[2025], [2026], [2027]]
future_predictions = model.predict(future_years)

plt.plot(
    [2025, 2026, 2027],
    future_predictions
)

plt.xlabel("Year")
plt.ylabel("Sales")

plt.title("Sales Forecast")

plt.show()
