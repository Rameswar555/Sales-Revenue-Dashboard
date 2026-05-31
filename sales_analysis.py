# ============================================================
#  Sales Revenue Performance Dashboard — Full Analysis
#  Author : Rameswar Kothala | Data Analyst
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

plt.rcParams.update({
    'figure.facecolor':'#0a0f1e','axes.facecolor':'#0f1829',
    'axes.edgecolor':'#1e3050','text.color':'#e8f0fe',
    'axes.labelcolor':'#8ba7d4','xtick.color':'#5a7ba8',
    'ytick.color':'#5a7ba8','grid.color':'#1a2a40',
    'font.family':'DejaVu Sans',
})
BLU,YEL,GRN,RED,ORG,PUR,TEA = '#4d96ff','#ffd93d','#6bcb77','#ff6b6b','#ff922b','#cc5de8','#4ecdc4'

df = pd.read_csv('Sales_Revenue_Dataset.csv', parse_dates=['Date'])

total_rev   = df['Revenue'].sum()
total_prof  = df['Profit'].sum()
avg_margin  = df['ProfitMargin'].mean()*100
avg_rev_cust= df.groupby('CustomerID')['Revenue'].sum().mean()
orders      = len(df)

monthly = df.groupby(df['Date'].dt.to_period('M'))['Revenue'].sum().reset_index()
monthly = monthly.sort_values('Date')
mom = (monthly.iloc[-1]['Revenue']/monthly.iloc[-2]['Revenue']-1)*100 if len(monthly)>=2 else 0

print("="*55)
print("  SALES REVENUE ANALYSIS — RAMESWAR KOTHALA")
print("="*55)
print(f"Total Revenue    : Rs.{total_rev/1e6:.2f}M")
print(f"Total Profit     : Rs.{total_prof/1e6:.2f}M")
print(f"Avg Profit Margin: {avg_margin:.1f}%")
print(f"Avg Rev/Customer : Rs.{avg_rev_cust:,.0f}")
print(f"Total Orders     : {orders:,}")
print(f"MoM Growth       : {mom:.1f}%")

# ── FIGURE 1: Main Dashboard ──────────────────────────────────
fig, axes = plt.subplots(3, 3, figsize=(22, 16))
fig.patch.set_facecolor('#0a0f1e')
fig.suptitle('Sales Revenue Performance Dashboard — Rameswar Kothala',
             fontsize=16, fontweight='bold', color='#e8f0fe', y=1.01)

# Row 0: KPI Cards (merged row)
for ax in axes[0]:
    ax.set_visible(False)
kpi_ax = fig.add_axes([0.03, 0.72, 0.94, 0.12])
kpi_ax.set_facecolor('#0a0f1e'); kpi_ax.axis('off')
kpis = [
    ('Total Revenue',    f'Rs.{total_rev/1e6:.2f}M',  BLU),
    ('Total Profit',     f'Rs.{total_prof/1e6:.2f}M', GRN),
    ('Profit Margin',    f'{avg_margin:.1f}%',         YEL),
    ('Avg Rev/Customer', f'Rs.{avg_rev_cust/1e3:.1f}K',ORG),
    ('Total Orders',     f'{orders:,}',                PUR),
    ('MoM Growth',       f'{mom:.1f}%',                TEA),
]
for i,(lbl,val,col) in enumerate(kpis):
    x = 0.08 + i*0.155
    rect = mpatches.FancyBboxPatch((x-0.065, 0.05), 0.13, 0.88,
        boxstyle='round,pad=0.02', facecolor='#0f1829', edgecolor=col,
        linewidth=1.8, transform=kpi_ax.transAxes, clip_on=False)
    kpi_ax.add_patch(rect)
    kpi_ax.text(x, 0.68, val, ha='center', va='center', fontsize=17,
                fontweight='bold', color=col, transform=kpi_ax.transAxes)
    kpi_ax.text(x, 0.22, lbl, ha='center', va='center', fontsize=9.5,
                color='#8ba7d4', transform=kpi_ax.transAxes)

# Row 1 Col 0-1: Monthly Revenue Trend
ax1 = fig.add_axes([0.05, 0.40, 0.58, 0.26])
ax1.set_facecolor('#0f1829')
mon_order = ['August','September','October','November','December',
             'January','February','March','April','May']
mon_rev = df.groupby('Month')['Revenue'].sum().reindex(mon_order, fill_value=0)
ax1.fill_between(range(len(mon_rev)), mon_rev.values/1e6, alpha=.18, color=BLU)
ax1.plot(range(len(mon_rev)), mon_rev.values/1e6, color=BLU, lw=2.5,
         marker='o', markersize=7, markerfacecolor=YEL, markeredgecolor=BLU)
for i, v in enumerate(mon_rev.values):
    ax1.annotate(f'Rs.{v/1e6:.1f}M', (i, v/1e6), (0, 9),
                 textcoords='offset points', ha='center', fontsize=8, color='#8ba7d4')
ax1.set_title('Monthly Revenue Trend', color='#e8f0fe', fontsize=12, pad=8)
ax1.set_xticks(range(len(mon_order)))
ax1.set_xticklabels([m[:3] for m in mon_order], fontsize=9, color='#5a7ba8')
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'Rs.{x:.0f}M'))
ax1.grid(axis='y', alpha=.25); ax1.set_xlim(-.5, len(mon_order)-.5)
for sp in ax1.spines.values(): sp.set_edgecolor('#1e3050')

# Row 1 Col 2: Category Donut
ax2 = fig.add_axes([0.68, 0.40, 0.28, 0.26])
ax2.set_facecolor('#0f1829')
cat_rev = df.groupby('Category')['Revenue'].sum()
wedges, texts, autos = ax2.pie(
    cat_rev.values, colors=[BLU, GRN, YEL], autopct='%1.1f%%',
    startangle=90, wedgeprops={'width': .55, 'edgecolor': '#0a0f1e', 'linewidth': 2},
    textprops={'color': '#e8f0fe', 'fontsize': 10}, pctdistance=.78)
for a in autos: a.set_fontweight('bold'); a.set_color('#0a0f1e')
ax2.legend(cat_rev.index, loc='lower center', bbox_to_anchor=(.5, -.15),
           ncol=3, fontsize=9, facecolor='#0f1829', labelcolor='#e8f0fe', framealpha=.5)
ax2.set_title('Revenue by Category', color='#e8f0fe', fontsize=12, pad=8)

# Row 2 Col 0: Region + Category Stacked
ax3 = fig.add_axes([0.05, 0.06, 0.28, 0.27])
ax3.set_facecolor('#0f1829')
pivot = df.groupby(['Region','Category'])['Revenue'].sum().unstack(fill_value=0)
pivot = pivot.loc[['South','Central','North','East','West']]
x = np.arange(len(pivot)); bot = np.zeros(len(pivot))
for cat, col in zip(pivot.columns, [BLU, GRN, YEL]):
    ax3.bar(x, pivot[cat]/1e6, .55, bottom=bot, color=col, label=cat, edgecolor='none')
    bot += pivot[cat].values/1e6
ax3.set_xticks(x); ax3.set_xticklabels(pivot.index, fontsize=9, color='#5a7ba8')
ax3.set_title('Revenue by Region & Category', color='#e8f0fe', fontsize=11, pad=8)
ax3.set_ylabel('Revenue (Rs.M)', fontsize=9)
ax3.legend(fontsize=8, facecolor='#0f1829', labelcolor='#e8f0fe', framealpha=.5)
ax3.grid(axis='y', alpha=.25)
for sp in ax3.spines.values(): sp.set_edgecolor('#1e3050')

# Row 2 Col 1: Top 8 Products
ax4 = fig.add_axes([0.38, 0.06, 0.28, 0.27])
ax4.set_facecolor('#0f1829')
tp = df.groupby('ProductName')['Revenue'].sum().sort_values(ascending=True).tail(8)
bar_cols = [BLU]*6 + [YEL, RED]
bars = ax4.barh(tp.index, tp.values/1e6, color=bar_cols[::-1][:len(tp)][::-1], edgecolor='none', height=.6)
for bar, v in zip(bars, tp.values):
    ax4.text(v/1e6+.05, bar.get_y()+bar.get_height()/2,
             f'Rs.{v/1e6:.1f}M', va='center', fontsize=8, color='#e8f0fe')
ax4.set_title('Top Products by Revenue', color='#e8f0fe', fontsize=11, pad=8)
ax4.set_xlabel('Revenue (Rs.M)', fontsize=9)
ax4.grid(axis='x', alpha=.25); ax4.set_xlim(0, tp.values.max()/1e6*1.22)
for sp in ax4.spines.values(): sp.set_edgecolor('#1e3050')

# Row 2 Col 2: Profit Margin by Region
ax5 = fig.add_axes([0.71, 0.06, 0.25, 0.27])
ax5.set_facecolor('#0f1829')
pm = df.groupby('Region')['ProfitMargin'].mean().mul(100).sort_values(ascending=False)
bar_pm_c = [GRN if v == pm.max() else RED if v == pm.min() else BLU for v in pm.values]
bars5 = ax5.bar(pm.index, pm.values, color=bar_pm_c, edgecolor='none', width=.55)
for bar, v in zip(bars5, pm.values):
    ax5.text(bar.get_x()+bar.get_width()/2, v+.15, f'{v:.1f}%',
             ha='center', fontsize=9, color='#e8f0fe')
ax5.set_title('Profit Margin % by Region', color='#e8f0fe', fontsize=11, pad=8)
ax5.set_ylabel('Profit Margin (%)', fontsize=9)
ax5.grid(axis='y', alpha=.25); ax5.set_ylim(0, pm.max()*1.2)
for sp in ax5.spines.values(): sp.set_edgecolor('#1e3050')

plt.savefig('sales_dashboard.png', dpi=150, bbox_inches='tight',
            facecolor='#0a0f1e', edgecolor='none')
plt.close()
print("\n✅ sales_dashboard.png saved!")

# ── FIGURE 2: Deep Dive ───────────────────────────────────────
fig2, axes2 = plt.subplots(1, 3, figsize=(20, 6))
fig2.patch.set_facecolor('#0a0f1e')
fig2.suptitle('Deep Dive — Quarterly Trends | Discount Impact | Top Customers',
              fontsize=14, fontweight='bold', color='#e8f0fe')

ax = axes2[0]
ax.set_facecolor('#0f1829')
qtr = df.groupby('Quarter')['Revenue'].sum().reindex(['Q1','Q2','Q3','Q4'], fill_value=0)
bars = ax.bar(qtr.index, qtr.values/1e6, color=[YEL,RED,BLU,GRN], edgecolor='none', width=.55)
for bar, v in zip(bars, qtr.values):
    ax.text(bar.get_x()+bar.get_width()/2, v/1e6+.2, f'Rs.{v/1e6:.1f}M',
            ha='center', fontsize=10, color='#e8f0fe')
ax.set_title('Quarterly Revenue', color='#e8f0fe', fontsize=13, pad=8)
ax.set_ylabel('Revenue (Rs.M)', fontsize=10); ax.grid(axis='y', alpha=.25)
ax.set_ylim(0, qtr.max()/1e6*1.2)
for sp in ax.spines.values(): sp.set_edgecolor('#1e3050')

ax = axes2[1]
ax.set_facecolor('#0f1829')
disc_bins = pd.cut(df['Discount'], [-.01,.04,.09,.14,.19,.25],
                   labels=['0%','5%','10%','15%','20%'])
disc_rev = df.groupby(disc_bins, observed=True)['Revenue'].mean()
ax.plot(range(len(disc_rev)), disc_rev.values/1e3, color=RED, lw=2.5,
        marker='o', markersize=8, markerfacecolor=YEL)
ax.fill_between(range(len(disc_rev)), disc_rev.values/1e3, alpha=.15, color=RED)
ax.set_xticks(range(len(disc_rev))); ax.set_xticklabels(disc_rev.index, fontsize=10)
ax.set_title('Avg Revenue vs Discount Level', color='#e8f0fe', fontsize=13, pad=8)
ax.set_xlabel('Discount Level', fontsize=10); ax.set_ylabel('Avg Revenue (Rs.K)', fontsize=10)
ax.grid(alpha=.25)
for sp in ax.spines.values(): sp.set_edgecolor('#1e3050')

ax = axes2[2]
ax.set_facecolor('#0f1829')
tc = df.groupby('CustomerName')['Revenue'].sum().sort_values(ascending=False).head(8)
bars = ax.barh(tc.index[::-1], tc.values[::-1]/1e3, color=BLU, edgecolor='none', height=.6)
for bar, v in zip(bars, tc.values[::-1]):
    ax.text(v/1e3+.3, bar.get_y()+bar.get_height()/2,
            f'Rs.{v/1e3:.1f}K', va='center', fontsize=9, color='#e8f0fe')
ax.set_title('Top 8 Customers by Revenue', color='#e8f0fe', fontsize=13, pad=8)
ax.set_xlabel('Total Revenue (Rs.K)', fontsize=10); ax.grid(axis='x', alpha=.25)
for sp in ax.spines.values(): sp.set_edgecolor('#1e3050')

plt.tight_layout()
plt.savefig('sales_deep_dive.png', dpi=150, bbox_inches='tight',
            facecolor='#0a0f1e', edgecolor='none')
plt.close()
print("✅ sales_deep_dive.png saved!")

# ── FIGURE 3: Heatmap ─────────────────────────────────────────
fig3, ax3 = plt.subplots(figsize=(14, 5))
fig3.patch.set_facecolor('#0a0f1e'); ax3.set_facecolor('#0f1829')
pivot_heat = df.pivot_table(values='Revenue', index='Category',
                             columns='Month', aggfunc='sum', fill_value=0)
pivot_heat = pivot_heat.reindex(columns=mon_order, fill_value=0)/1e6
sns.heatmap(pivot_heat, ax=ax3, cmap='YlOrRd', annot=True, fmt='.1f',
            linewidths=.5, linecolor='#0a0f1e',
            annot_kws={'size':10, 'color':'#111'},
            cbar_kws={'label':'Revenue (Rs.M)'})
ax3.set_title('Revenue Heatmap — Category x Month (Rs.M)',
              color='#e8f0fe', fontsize=14, pad=10)
ax3.set_xlabel('Month', fontsize=11); ax3.set_ylabel('Category', fontsize=11)
ax3.set_xticklabels([m[:3] for m in mon_order], rotation=0, fontsize=10)
plt.tight_layout()
plt.savefig('sales_heatmap.png', dpi=150, bbox_inches='tight',
            facecolor='#0a0f1e', edgecolor='none')
plt.close()
print("✅ sales_heatmap.png saved!")
print("\n✅ All Analysis Complete!")
