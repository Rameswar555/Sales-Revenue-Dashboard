# 💰 Sales Revenue Performance Dashboard

> **Author:** Rameswar Kothala | Data Analyst
> **Tools:** Python · Power BI · Pandas · NumPy · Matplotlib · Seaborn
> **Dataset:** 7,200 orders · 16 features · Aug 2024 – May 2025

---

## 📌 Project Overview

This project performs a complete **Sales Revenue Performance Analysis** on a retail dataset of 7,200 orders across 5 regions, 3 product categories, and 200+ customers. The goal is to identify revenue trends, top-performing products, regional profitability, and the impact of discounts on revenue.

---

## 📁 Project Structure

```
Sales-Revenue-Dashboard/
│
├── 📄 Sales_Revenue_Dataset.csv     ← Main dataset (7,200 rows, 16 columns)
├── 🐍 sales_analysis.py             ← Full Python EDA + 3 dashboard charts
├── 🐍 sales_notebook.py             ← Step-by-step Jupyter-style analysis
├── 🐍 generate_dataset.py           ← Script used to generate the dataset
├── 📊 sales_dashboard.png           ← Main dashboard (6 charts + KPI cards)
├── 📊 sales_deep_dive.png           ← Deep dive (quarterly, discount, customers)
├── 📊 sales_heatmap.png             ← Revenue heatmap (Category x Month)
└── 📄 README.md                     ← Project documentation
```

---

## 📊 Dataset Features

| Column | Description |
|---|---|
| OrderID | Unique order identifier |
| Date | Order date |
| Month | Month name |
| Quarter | Q1 / Q2 / Q3 / Q4 |
| Year | Order year |
| CustomerID | Unique customer ID |
| CustomerName | Customer full name |
| Region | South / Central / North / East / West |
| Category | Electronics / Furniture / Stationery |
| ProductName | Name of the product sold |
| Quantity | Units ordered |
| UnitPrice | Price per unit (Rs.) |
| Discount | Discount applied (0 to 0.20) |
| Revenue | Final revenue after discount (Rs.) |
| Profit | Profit earned on the order (Rs.) |
| ProfitMargin | Profit as a fraction of revenue |

---

## 🔍 Key Findings

### 📈 KPI Summary
| Metric | Value |
|---|---|
| Total Revenue | Rs.178.94M |
| Total Profit | Rs.35.61M |
| Avg Profit Margin | 19.9% |
| Avg Revenue/Customer | Rs.894,719 |
| Total Orders | 7,200 |
| MoM Growth | Tracked monthly |

### 🛒 Revenue by Category
| Category | Revenue | Share |
|---|---|---|
| Electronics | Rs.131.73M | 73.6% |
| Furniture | Rs.47.07M | 26.3% |
| Stationery | Rs.0.15M | 0.1% |

### 🗺️ Revenue by Region
| Region | Revenue |
|---|---|
| South | Rs.41.61M |
| Central | Rs.39.32M |
| West | Rs.36.26M |
| East | Rs.34.04M |
| North | Rs.27.72M |

### 📅 Seasonal Trend
- **Q4 (Oct–Dec)** — Peak sales season 🔴
- **Q1 (Jan–Mar)** — Strong follow-up quarter
- **Q2 (Apr–Jun)** — Lowest revenue period

### 💸 Discount Impact
- Higher discounts (15–20%) **reduce average revenue** significantly
- Optimal discount range: **5–10%** balances volume and revenue

---

## 💡 Recommendations

1. ✅ **Double down on Electronics** — 73.6% of revenue, high margin
2. ✅ **Promote in Q2** — Weakest quarter needs targeted campaigns
3. ✅ **Grow North Region** — Lowest revenue, high growth potential
4. ⚠️ **Cap discounts at 10%** — Beyond that, revenue drops
5. ⚠️ **Upsell Furniture** — Strong category with room to grow

---

## 🚀 How to Run

```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn

# Generate fresh dataset
python generate_dataset.py

# Run full analysis + generate charts
python sales_analysis.py

# Or run step-by-step in Jupyter
jupyter notebook sales_notebook.py
```

---

## 📊 Dashboard Preview

![Sales Dashboard](sales_dashboard.png)

![Deep Dive Analysis](sales_deep_dive.png)

![Revenue Heatmap](sales_heatmap.png)

---

## 🔗 Connect with Me

- 🐙 GitHub: [github.com/Rameswar555](https://github.com/Rameswar555)
- 💼 LinkedIn: [linkedin.com/in/rameswar-kothal](https://linkedin.com/in/rameswar-kothal)
- ✉️ Email: rameswarkothal@gmail.com

---

*Made with ❤️ by Rameswar Kothala · Data Analyst · Bhubaneswar, Odisha*
