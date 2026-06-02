import matplotlib.pyplot as plt

def analyze_data(df):
    print("\nDataset Summary")
    print(df.describe())

    plt.scatter(df["Income"], df["Visits"])
    plt.xlabel("Income")
    plt.ylabel("Visits")
    plt.title("Income vs Visits")
    plt.show()