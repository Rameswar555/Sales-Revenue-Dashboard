# ============================================================
#  Sales Revenue Analysis — Step-by-Step Notebook
#  Author: Rameswar Kothala | Data Analyst
#  Run each cell in Jupyter Notebook
# ============================================================

# CELL 1 — Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
print("Libraries loaded successfully!")

# CELL 2 — Load Dataset
df = pd.read_csv('Sales_Revenue_Dataset.csv', parse_dates=['Date'])
print(f"Dataset Shape: {df.shape}")
print(df.head())

# CELL 3 — Dataset Info
print(df.info())
print("\nMissing Values:\n", df.isnull().sum())
print("\nColumn Types:\n", df.dtypes)

# CELL 4 — Summary Statistics
print(df.describe().round(2))

# CELL 5 — KPI Summary
total_rev  = df['Revenue'].sum()
total_prof = df['Profit'].sum()
avg_margin = df['ProfitMargin'].mean()*100
orders     = len(df)
print(f"Total Revenue    : Rs.{total_rev/1e6:.2f}M")
print(f"Total Profit     : Rs.{total_prof/1e6:.2f}M")
print(f"Avg Profit Margin: {avg_margin:.1f}%")
print(f"Total Orders     : {orders:,}")

# CELL 6 — Revenue by Category
print(df.groupby('Category')['Revenue'].sum().sort_values(ascending=False))

# CELL 7 — Revenue by Region
print(df.groupby('Region')['Revenue'].sum().sort_values(ascending=False))

# CELL 8 — Monthly Revenue Trend
monthly = df.groupby('Month')['Revenue'].sum()
print(monthly.sort_values(ascending=False))

# CELL 9 — Quarterly Revenue
print(df.groupby('Quarter')['Revenue'].sum().reindex(['Q1','Q2','Q3','Q4']))

# CELL 10 — Top 10 Products
print(df.groupby('ProductName')['Revenue'].sum().sort_values(ascending=False).head(10))

# CELL 11 — Top 10 Customers
print(df.groupby('CustomerName')['Revenue'].sum().sort_values(ascending=False).head(10))

# CELL 12 — Profit Margin by Region
print(df.groupby('Region')['ProfitMargin'].mean().mul(100).round(2).sort_values(ascending=False))

# CELL 13 — Discount vs Revenue Correlation
print(f"Correlation (Discount vs Revenue): {df['Discount'].corr(df['Revenue']):.3f}")
print(df.groupby('Discount')['Revenue'].mean().round(0))

# CELL 14 — Revenue by Contract Type
print(df.groupby('ContractType' if 'ContractType' in df.columns else 'Category')['Revenue'].sum())

# CELL 15 — Correlation Matrix
num_cols = ['Quantity','UnitPrice','Discount','Revenue','Profit','ProfitMargin']
print(df[num_cols].corr().round(3))
