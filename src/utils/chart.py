import matplotlib.pyplot as plt


def plot_lab_chart(df):
    """
    Plot normalized values so different scales look comparable
    """

    labels = df["Test"]
    normalized = []

    for _, row in df.iterrows():
        low, high = map(float, row["Range"].split("-"))
        value = row["Value"]

        normalized.append(value / high)

    plt.figure(figsize=(10, 5))
    colors = ["red" if s != "Normal" else "green" for s in df["Status"]]
    plt.bar(labels, normalized, color=colors)


    plt.axhline(1.0)  # upper limit line
    plt.ylabel("Normalized (1 = upper limit)")
    plt.xticks(rotation=60)
    plt.tight_layout()

    return plt
