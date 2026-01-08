"""
Additional Visualizations for Retail Sales Analysis
This script generates supplementary charts to complement the main analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
plt.style.use('default')
sns.set_palette("husl")

# ============================================
# Load Data
# ============================================
print("Loading data...")
# Get the project root directory
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
data_path = os.path.join(project_root, 'dataset', 'retail_transactions.csv')

df = pd.read_csv(data_path)
df['order_date'] = pd.to_datetime(df['order_date'])

# ============================================
# Prepare RFM Data (Same as main analysis)
# ============================================
print("Calculating RFM scores...")
latest_date = df['order_date'].max()

rfm = df.groupby('customer_id').agg({
    'order_date': lambda x: (latest_date - x.max()).days,
    'order_id': 'count',
    'revenue': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

# Calculate RFM Scores
def calculate_rfm_scores(rfm):
    r_labels = [4, 3, 2, 1]
    rfm['R_Score'] = pd.qcut(rfm['Recency'], q=4, labels=r_labels, duplicates='drop')
    
    f_labels = [1, 2, 3, 4]
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), q=4, labels=f_labels, duplicates='drop')
    
    m_labels = [1, 2, 3, 4]
    rfm['M_Score'] = pd.qcut(rfm['Monetary'].rank(method='first'), q=4, labels=m_labels, duplicates='drop')
    
    rfm[['R_Score','F_Score','M_Score']] = rfm[['R_Score','F_Score','M_Score']].astype(int)
    rfm['RFM_Score'] = rfm['R_Score'] + rfm['F_Score'] + rfm['M_Score']
    
    return rfm

rfm = calculate_rfm_scores(rfm)

rfm['Segment'] = pd.cut(
    rfm['RFM_Score'],
    bins=[0,5,8,12],
    labels=['Low Value','Medium Value','High Value']
)

# ============================================
# VISUALIZATION 1: Customer Segments Distribution
# ============================================
print("Creating customer segments distribution chart...")

plt.figure(figsize=(10, 6))
segment_counts = rfm['Segment'].value_counts().sort_index()

# Create bar chart
bars = plt.bar(segment_counts.index, segment_counts.values, 
               color=['#ff6b6b', '#ffd93d', '#6bcf7f'], 
               edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}',
             ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.title('Customer Distribution by Segment', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Customer Segment', fontsize=12, fontweight='bold')
plt.ylabel('Number of Customers', fontsize=12, fontweight='bold')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()

# Save the plot
plt.savefig('customer_segments.png', dpi=300, bbox_inches='tight')
print("✓ Saved: customer_segments.png")
print("   → Shows how customers are distributed across Low, Medium, and High Value segments")
print("   → Helps identify which segment has the most customers")
print()
plt.close()

# ============================================
# VISUALIZATION 2: Revenue by Customer Segment
# ============================================
print("Creating revenue by segment chart...")

# Calculate revenue by segment
df_with_segment = df.merge(rfm[['Segment']].reset_index(), on='customer_id', how='left')
revenue_by_segment = df_with_segment.groupby('Segment')['revenue'].sum().sort_index()

plt.figure(figsize=(10, 6))
bars = plt.bar(revenue_by_segment.index, revenue_by_segment.values,
               color=['#ff6b6b', '#ffd93d', '#6bcf7f'],
               edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${height:,.0f}',
             ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.title('Total Revenue by Customer Segment', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Customer Segment', fontsize=12, fontweight='bold')
plt.ylabel('Revenue ($)', fontsize=12, fontweight='bold')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()

# Save the plot
plt.savefig('revenue_by_segment.png', dpi=300, bbox_inches='tight')
print("✓ Saved: revenue_by_segment.png")
print("   → Reveals which customer segment generates the most revenue")
print("   → Critical for targeting marketing efforts and resource allocation")
print()
plt.close()

# ============================================
# VISUALIZATION 3: Regional Performance (Enhanced)
# ============================================
print("Creating enhanced regional performance chart...")

region_data = df.groupby('region').agg({
    'revenue': 'sum',
    'order_id': 'nunique'
}).sort_values('revenue', ascending=False)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Revenue by region
colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(region_data)))
bars1 = ax1.bar(region_data.index, region_data['revenue'], color=colors, edgecolor='black', linewidth=1.5)

for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
             f'${height/1000:.0f}K',
             ha='center', va='bottom', fontsize=10, fontweight='bold')

ax1.set_title('Revenue by Region', fontsize=14, fontweight='bold')
ax1.set_xlabel('Region', fontsize=11, fontweight='bold')
ax1.set_ylabel('Revenue ($)', fontsize=11, fontweight='bold')
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.tick_params(axis='x', rotation=45)

# Orders by region
bars2 = ax2.bar(region_data.index, region_data['order_id'], color=colors, edgecolor='black', linewidth=1.5)

for bar in bars2:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}',
             ha='center', va='bottom', fontsize=10, fontweight='bold')

ax2.set_title('Orders by Region', fontsize=14, fontweight='bold')
ax2.set_xlabel('Region', fontsize=11, fontweight='bold')
ax2.set_ylabel('Number of Orders', fontsize=11, fontweight='bold')
ax2.grid(axis='y', alpha=0.3, linestyle='--')
ax2.tick_params(axis='x', rotation=45)

print("   → Compares revenue and order volume across different regions")
print("   → Identifies top-performing and underperforming regions")
print()
plt.tight_layout()
plt.savefig('regional_performance.png', dpi=300, bbox_inches='tight')
print("✓ Saved: regional_performance.png")
plt.close()

# ============================================
# VISUALIZATION 4: Product Category Performance Matrix
# ============================================
print("Creating product category performance matrix...")

category_performance = df.groupby('product_category').agg({
    'revenue': 'sum',
    'order_id': 'nunique',
    'customer_id': 'nunique'
}).sort_values('revenue', ascending=False)

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

# Revenue
axes[0].barh(category_performance.index, category_performance['revenue'], 
             color='steelblue', edgecolor='black', linewidth=1.2)
axes[0].set_title('Revenue by Category', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Revenue ($)', fontsize=10, fontweight='bold')
axes[0].grid(axis='x', alpha=0.3, linestyle='--')

# Orders
axes[1].barh(category_performance.index, category_performance['order_id'],
             color='coral', edgecolor='black', linewidth=1.2)
axes[1].set_title('Orders by Category', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Number of Orders', fontsize=10, fontweight='bold')
axes[1].grid(axis='x', alpha=0.3, linestyle='--')

# Customers
axes[2].barh(category_performance.index, category_performance['customer_id'],
             color='mediumseagreen', edgecolor='black', linewidth=1.2)
axes[2].set_title('Customers by Category', fontsize=13, fontweight='bold')
axes[2].set_xlabel('Number of Customers', fontsize=10, fontweight='bold')
axes[2].grid(axis='x', alpha=0.3, linestyle='--')

print("   → Shows comprehensive product category performance across 3 key metrics")
print("   → Helps identify best-selling categories and customer engagement patterns")
print()
plt.tight_layout()
plt.savefig('category_performance_matrix.png', dpi=300, bbox_inches='tight')
print("✓ Saved: category_performance_matrix.png")
plt.close()

# ============================================
# VISUALIZATION 5: Customer Value Heatmap (RFM)
# ============================================
print("Creating RFM heatmap...")

# Create RFM matrix
rfm_pivot = rfm.groupby(['R_Score', 'F_Score']).size().unstack(fill_value=0)

plt.figure(figsize=(10, 8))
sns.heatmap(rfm_pivot, annot=True, fmt='d', cmap='YlOrRd', 
            linewidths=0.5, linecolor='black', cbar_kws={'label': 'Number of Customers'})
plt.title('Customer Distribution by Recency and Frequency Scores', 
          fontsize=14, fontweight='bold', pad=20)
print("   → Displays customer concentration across Recency and Frequency dimensions")
print("   → Darker cells indicate more customers; helps identify engagement patterns")
print()
plt.close()

print("\n" + "="*50)
print("All visualizations generated successfully!")
print("="*50)
print("\nGenerated files:")
print("  1. customer_segments.png - Customer distribution by value segment")
print("  2. revenue_by_segment.png - Revenue contribution by segment")
print("  3. regional_performance.png - Regional revenue & order comparison")
print("  4. category_performance_matrix.png - Product category metrics dashboard")
print("  5. rfm_heatmap.png - Customer engagement heatmap")
print("  1. customer_segments.png")
print("  2. revenue_by_segment.png")
print("  3. regional_performance.png")
print("  4. category_performance_matrix.png")
print("  5. rfm_heatmap.png")
