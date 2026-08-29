import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================
st.set_page_config(page_title="Supply Chain Analytics", page_icon="📊", layout="wide")
st.title("📦 Retail Inventory Optimization Dashboard")
st.markdown("Interactive KPI tracking for Stockouts, Inventory Age, and Supplier Performance.")

# ==========================================
# 2. DATA LOADING (Mocked via CSV for GitHub)
# ==========================================
@st.cache_data
def load_data():
    try:
        kpi_df = pd.read_csv('kpi_output.csv')
        supplier_df = pd.read_csv('supplier_performance.csv')
    except FileNotFoundError:
        # Fallback dummy data so the app doesn't crash if CSVs are missing
        kpi_df = pd.DataFrame({
            'ProductID': ['P1', 'P2', 'P3', 'P4'],
            'unique_storeid': ['S1_East', 'S2_West', 'S1_East', 'S2_West'],
            'StockoutRate': [12.5, 5.0, 45.2, 2.1],
            'AverageInventoryAge_Days': [15, 45, 5, 60],
            'AvgInventoryValue': [1500, 8500, 200, 12000]
        })
        supplier_df = pd.DataFrame({
            'Category': ['Electronics', 'Clothing', 'Electronics', 'Toys'],
            'DeliveryLag': [8, 4, 10, 3],
            'LeadTimeDays': [7, 5, 7, 4],
            'OnTimeFlag': ['No', 'Yes', 'No', 'Yes']
        })
    return kpi_df, supplier_df

kpi_data, supplier_data = load_data()

# ==========================================
# 3. TOP LEVEL METRICS
# ==========================================
st.markdown("### 🏆 High-Level Supply Chain Metrics")
col1, col2, col3 = st.columns(3)

avg_stockout = kpi_data['StockoutRate'].mean()
total_value = kpi_data['AvgInventoryValue'].sum()
on_time_rate = (supplier_data['OnTimeFlag'] == 'Yes').mean() * 100

col1.metric("Average Stockout Risk", f"{avg_stockout:.1f}%", delta="-2.1%", delta_color="inverse")
col2.metric("Total Capital Tied in Inventory", f"${total_value:,.0f}")
col3.metric("Supplier On-Time Delivery Rate", f"{on_time_rate:.1f}%")

st.divider()

# ==========================================
# 4. MATPLOTLIB VISUALIZATIONS
# ==========================================
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.markdown("#### 🚨 Stockout Risk vs. Inventory Age")
    st.caption("Identify items that are stocking out too often or sitting on shelves too long (High DSI).")
    
    # Create Matplotlib Scatter Plot
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    
    # Scale down sizes slightly so bubbles aren't too massive
    sizes = kpi_data['AvgInventoryValue'] / 15 
    
    scatter = ax1.scatter(
        kpi_data['AverageInventoryAge_Days'], 
        kpi_data['StockoutRate'], 
        s=sizes, 
        c=kpi_data['StockoutRate'], 
        cmap='Reds', 
        alpha=0.7, 
        edgecolors='black'
    )
    
    ax1.set_xlabel("Days Sales of Inventory (DSI)")
    ax1.set_ylabel("Stockout Rate (%)")
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # Add a colorbar
    cbar = fig1.colorbar(scatter, ax=ax1)
    cbar.set_label('Stockout Rate (%)')
    
    # Render in Streamlit
    st.pyplot(fig1)

with col_chart2:
    st.markdown("#### 🚚 Supplier Performance by Category")
    st.caption("Compare actual delivery lags against expected lead times.")
    
    # Aggregate data for the bar chart
    sup_agg = supplier_data.groupby('Category')[['DeliveryLag', 'LeadTimeDays']].mean().reset_index()
    
    # Create Matplotlib Grouped Bar Chart
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    
    x = np.arange(len(sup_agg['Category']))  # the label locations
    width = 0.35  # the width of the bars
    
    # Plotting both sets of bars
    ax2.bar(x - width/2, sup_agg['DeliveryLag'], width, label='Avg Delivery Lag', color='indianred')
    ax2.bar(x + width/2, sup_agg['LeadTimeDays'], width, label='Expected Lead Time', color='lightslategray')
    
    # Formatting
    ax2.set_ylabel('Days')
    ax2.set_xticks(x)
    ax2.set_xticklabels(sup_agg['Category'])
    ax2.legend()
    
    # Render in Streamlit
    st.pyplot(fig2)

# ==========================================
# 5. DATA EXPLORER
# ==========================================
st.markdown("### 🗄️ Raw Data Explorer")
with st.expander("View KPI Data Table"):
    st.dataframe(kpi_data.style.background_gradient(subset=['StockoutRate'], cmap='Reds'))