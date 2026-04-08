import matplotlib.pyplot as plt
import seaborn as sns

def plot_top_products(data):
    data.plot(kind='bar')
    plt.title("Top Products by Revenue")
    plt.show()

def plot_sales_trend(data):
    data.plot()
    plt.title("Sales Trend Over Time")
    plt.show()

def plot_category_profit(data):
    sns.barplot(x=data.index, y=data.values)
    plt.title("Profit by Category")
    plt.show()

def plot_region_profit(data):
    sns.barplot(x=data.index, y=data.values)
    plt.title("Profit by Region")
    plt.show()