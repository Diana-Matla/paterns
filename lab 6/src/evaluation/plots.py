import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def plot_predictions(y_true, y_pred, path):
    figure, axis = plt.subplots(figsize=(6, 6))
    axis.scatter(y_true, y_pred, s=14, alpha=0.6)
    limits = [min(y_true.min(), y_pred.min()), max(y_true.max(), y_pred.max())]
    axis.plot(limits, limits, color="black", linewidth=1)
    axis.set_xlabel("Фактична ціна, USD")
    axis.set_ylabel("Прогноз, USD")
    axis.set_title("Прогноз і фактична ціна")
    figure.tight_layout()
    figure.savefig(path, dpi=150)
    plt.close(figure)


def plot_residuals(y_true, y_pred, path):
    figure, axis = plt.subplots(figsize=(7, 4))
    axis.hist(y_true - y_pred, bins=30, edgecolor="white")
    axis.set_xlabel("Залишок (факт − прогноз), USD")
    axis.set_ylabel("Кількість будинків")
    axis.set_title("Розподіл залишків")
    figure.tight_layout()
    figure.savefig(path, dpi=150)
    plt.close(figure)
