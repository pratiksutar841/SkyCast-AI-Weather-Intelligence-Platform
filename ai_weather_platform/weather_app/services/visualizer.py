import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from .utils import CHART_DIR

class Visualizer:
    @staticmethod
    def save_line_chart(values, labels, title, filename):
        plt.figure(figsize=(10, 4))
        sns.set_style('darkgrid')
        plt.plot(labels, values, marker='o', linewidth=2)
        plt.title(title)
        plt.xticks(rotation=30)
        plt.tight_layout()
        path = CHART_DIR / filename
        plt.savefig(path, dpi=150)
        plt.close()
        return str(path)

    @staticmethod
    def save_heatmap(matrix, x_labels, y_labels, title, filename):
        plt.figure(figsize=(10, 5))
        sns.heatmap(matrix, annot=False, cmap='coolwarm', xticklabels=x_labels, yticklabels=y_labels)
        plt.title(title)
        plt.tight_layout()
        path = CHART_DIR / filename
        plt.savefig(path, dpi=150)
        plt.close()
        return str(path)
