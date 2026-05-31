import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

products = {
    'Electronics': ['Laptop','Smartphone','Tablet','Monitor','Headphones','Smartwatch','Keyboard','Mouse','Webcam','Speaker'],
    'Furniture':   ['Office Chair','Desk','Bookshelf','Cabinet','Sofa','Bed Frame','Dining Table','Wardrobe','TV Stand','Study Table'],
    'Stationery':  ['Notebook','Pen Set','Stapler','File Folder','Marker Set','Sticky Notes','Scissors','Calculator','Ruler','Tape']
}
regions    = ['South','Central','North','East','West']
customers  = [f"CUST{str(i).zfill(4)}" for i in range(1, 201)]
names      = ['Zaid Bajaj','Zaid Naidu','Yusuf Raza','Yash Al-Farsi','Aryan Mehta',
              'Priya Sharma','Raj Patel','Neha Gupta','Amit Kumar','Sana Khan',
              'Rohit Singh','Pooja Verma','Karan Joshi','Divya Nair','Anil Reddy']
cust_names = {c: random.choice(names) for c in customers}
cust_region = {c: random.choice(regions) for c in customers}

start_date = datetime(2024, 8, 1)
end_date   = datetime(2025, 5, 31)

rows = []
for _ in range(7200):
    cat   = random.choices(list(products.keys()), weights=[59,39,2])[0]
    prod  = random.choice(products[cat])
    cust  = random.choice(customers)
    reg   = cust_region[cust]

    # Seasonal weight — Q4 peaks
    date = start_date + timedelta(days=random.randint(0,(end_date-start_date).days))
    month = date.month
    seasonal = 1.0
    if month in [11,12]: seasonal = 1.8
    elif month in [1,2]: seasonal = 1.3
    elif month in [3,4]: seasonal = 0.9
    elif month in [5,6]: seasonal = 0.7

    base_prices = {'Electronics':15000,'Furniture':8000,'Stationery':500}
    price = round(np.random.normal(base_prices[cat], base_prices[cat]*0.3), 2)
    price = max(price, base_prices[cat]*0.3)
    qty   = random.choices([1,2,3,4,5], weights=[50,25,12,8,5])[0]
    disc  = round(random.choices([0,.05,.1,.15,.2],[40,25,20,10,5])[0], 2)
    rev   = round(price * qty * (1-disc) * seasonal, 2)
    profit_margin = round(random.uniform(0.08, 0.32), 3)
    profit = round(rev * profit_margin, 2)

    rows.append({
        'OrderID':        f"ORD{str(len(rows)+1).zfill(5)}",
        'Date':           date.strftime('%Y-%m-%d'),
        'Month':          date.strftime('%B'),
        'Quarter':        f"Q{(date.month-1)//3+1}",
        'Year':           date.year,
        'CustomerID':     cust,
        'CustomerName':   cust_names[cust],
        'Region':         reg,
        'Category':       cat,
        'ProductName':    prod,
        'Quantity':       qty,
        'UnitPrice':      round(price, 2),
        'Discount':       disc,
        'Revenue':        rev,
        'Profit':         profit,
        'ProfitMargin':   profit_margin,
    })

df = pd.DataFrame(rows)
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date').reset_index(drop=True)

df.to_csv('/home/claude/sales_revenue_project/Sales_Revenue_Dataset.csv', index=False)
print(f"Dataset: {len(df)} rows × {len(df.columns)} cols")
print(f"Total Revenue : ₹{df['Revenue'].sum()/1e6:.2f}M")
print(f"Total Profit  : ₹{df['Profit'].sum()/1e6:.2f}M")
print(f"Avg Rev/Order : ₹{df['Revenue'].mean():,.0f}")
print(f"Date Range    : {df['Date'].min().date()} → {df['Date'].max().date()}")
print(df.head(3))
