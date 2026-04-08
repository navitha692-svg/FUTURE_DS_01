from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.analysis import *
from src.visualization import *

# Load data
df = load_data("data/sales_data.csv")

# Clean data
df = clean_data(df)

# Analysis
product_rev = revenue_by_product(df)
trend = sales_trend(df)
category_profit = profit_by_category(df)
region_profit = region_performance(df)

# Visualization
plot_top_products(product_rev)
plot_sales_trend(trend)
plot_category_profit(category_profit)
plot_region_profit(region_profit)