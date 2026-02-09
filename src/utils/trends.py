import matplotlib.pyplot as plt


def plot_trend(df, test_name):
    data = df[df["test_name"] == test_name]

    if data.empty:
        return None

    plt.figure(figsize=(6, 4))
    plt.plot(data["report_date"], data["value"], marker="o")
    plt.title(f"{test_name} Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()

    return plt
