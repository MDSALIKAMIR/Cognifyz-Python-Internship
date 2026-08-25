import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Set visual style
sns.set_theme(style="whitegrid")

# Sample Dataset
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Monthly_Sales': [12000, 15000, 18000, 14000, 22000, 26000],
    'Product': ['Laptops', 'Smartphones', 'Headphones', 'Tablets'],
    'Product_Sales': [45000, 35000, 12000, 15000],
    'Region': ['North', 'South', 'East', 'West'],
    'Region_Sales': [30000, 25000, 20000, 32000]
}

df_monthly = pd.DataFrame({'Month': data['Month'], 'Sales': data['Monthly_Sales']})
df_product = pd.DataFrame({'Product': data['Product'], 'Sales': data['Product_Sales']})
df_region = pd.DataFrame({'Region': data['Region'], 'Sales': data['Region_Sales']})

# Setup Figure Layout (1 row, 3 subplots)
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Sales Performance Dashboard', fontsize=16, fontweight='bold')

# 1. Line Chart — Monthly Sales
sns.lineplot(ax=axes[0], data=df_monthly, x='Month', y='Sales', marker='o', color='blue', linewidth=2.5)
axes[0].set_title('Monthly Sales Trend (Line Chart)')
axes[0].set_ylabel('Sales ($)')

# 2. Bar Chart — Product-wise Sales
sns.barplot(ax=axes[1], data=df_product, x='Product', y='Sales', palette='Blues_d')
axes[1].set_title('Product-wise Sales (Bar Chart)')
axes[1].set_ylabel('Sales ($)')

# 3. Pie Chart — Region-wise Sales
axes[2].pie(df_region['Sales'], labels=df_region['Region'], autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
axes[2].set_title('Region-wise Sales Distribution (Pie Chart)')

plt.tight_layout()
plt.savefig('sales_dashboard.png')
print("Dashboard saved successfully as 'sales_dashboard.png'. Displaying plots...")
plt.show()