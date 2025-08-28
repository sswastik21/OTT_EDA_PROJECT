import matplotlib.pyplot as plt
import seaborn as sns

def plot_bar(data, title, xlabel, ylabel, color='skyblue'):
    plt.figure(figsize=(10, 5))
    sns.barplot(x=data.index, y=data.values, palette=color)
    plt.title(title, fontsize=14)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def save_plot(filename):
    plt.savefig(f'../outputs/{filename}', dpi=300, bbox_inches='tight')
