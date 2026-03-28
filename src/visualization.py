import matplotlib.pyplot as plt
import seaborn as sns

# Style set
sns.set(style="whitegrid")


# 🔹 1. Top 10 States by Transaction Amount
def plot_top_states(df):
    top_states = df.groupby("state")["amount"].sum().sort_values(ascending=False).head(10)

    plt.figure(figsize=(10, 6))
    top_states.plot(kind='bar')
    plt.title("Top 10 States by Transaction Amount")
    plt.xlabel("State")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# 🔹 2. Year-wise Transaction Growth
def plot_yearly_growth(df):
    yearly = df.groupby("year")["amount"].sum()

    plt.figure(figsize=(8, 5))
    yearly.plot(kind='line', marker='o')
    plt.title("Year-wise Transaction Growth")
    plt.xlabel("Year")
    plt.ylabel("Total Amount")
    plt.grid()
    plt.show()


# 🔹 3. Payment Type Distribution
def plot_payment_types(df):
    payment = df.groupby("type")["amount"].sum()

    plt.figure(figsize=(8, 8))
    payment.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Payment Type Distribution")
    plt.ylabel("")
    plt.show()


# 🔹 4. State vs Year Heatmap
def plot_heatmap(df):
    pivot = df.pivot_table(values="amount", index="state", columns="year", aggfunc="sum")

    plt.figure(figsize=(12, 8))
    sns.heatmap(pivot, cmap="coolwarm")
    plt.title("State vs Year Transaction Heatmap")
    plt.show()


# 🔹 5. Top 5 States Comparison (Bar + Line)
def plot_combined(df):
    top_states = df.groupby("state")["amount"].sum().sort_values(ascending=False).head(5)

    plt.figure(figsize=(10, 6))
    top_states.plot(kind='bar')
    top_states.plot(kind='line', marker='o', color='red')
    plt.title("Top 5 States Comparison")
    plt.show()