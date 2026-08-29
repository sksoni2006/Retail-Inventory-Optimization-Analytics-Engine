# 📊 Retail Inventory Optimization & Analytics Engine

An advanced, end-to-end SQL data pipeline and analytics engine designed to optimize retail supply chain operations. This project transforms raw retail data into a normalized relational schema and leverages advanced SQL techniques (CTEs, Window Functions, Statistical Aggregation) to generate actionable insights on inventory health, supplier performance, and stockout risks. The backend pipeline is integrated with an interactive **Python/Streamlit dashboard** for real-time visualization.

---

## 🖥️ Interactive KPI Dashboard

The project features a fully interactive web application built with **Streamlit** and **Matplotlib** to visualize the final outputs of the SQL pipeline.

![Dashboard Preview]<img width="1456" height="620" alt="Graph" src="https://github.com/user-attachments/assets/145ce8cf-1b1f-4713-b175-b48629637221" />


* **Stockout Risk vs. Inventory Age:** A scatter plot identifying items that are stocking out too often or sitting on shelves too long (High Days Sales of Inventory).
* **Supplier Performance:** A grouped bar chart comparing actual delivery lags against expected lead times to track vendor reliability by category.

---

## 🗄️ Entity-Relationship Diagram (ERD)

The database follows a highly optimized relational structure to handle time-series retail data efficiently.

![ER Diagram]<img width="713" height="672" alt="ERD Diagram" src="https://github.com/user-attachments/assets/fa14483d-e08c-4464-852c-50215b3fcf17" />


### Schema Overview
* **`Product`**: Master table storing `ProductID`, `Category`, and dynamically assigned `LeadTimeDays`.
* **`Store`**: Master table storing geographic information mapped via an engineered `unique_storeid`.
* **`Sales`**: Transactional fact table tracking daily `UnitsSold`, `DemandForecast`, and external factors (weather, promotions, competitor pricing).
* **`InventorySnapshot`**: Daily time-series table tracking `InventoryLevel` and automatic `LowLevelDetection` flags.
* **`PriceHistory`**: Tracks historical pricing and discount strategies over time.

---

## 🚀 Key Features & Business Logic

* **Schema Normalization:** Engineered a robust relational database architecture with composite primary keys and strict foreign key constraints to ensure data integrity.
* **Reorder Point (ROP) Estimation:** Implemented dynamic ROP calculations factoring in category-specific lead times, average daily demand, and standard deviation of demand (Safety Stock).
* **Inventory Turnover Analysis:** Utilized `NTILE(4)` window functions to categorize products into 'Fast-Moving', 'Moderate', and 'Slow-Moving' quartiles.
* **Supplier Performance Tracking:** Applied `LAG()` window functions to track delivery lags and automatically flag on-time vs. delayed replenishments based on expected lead times.
* **KPI Generation:** Automated the calculation of critical metrics, including **Stockout Rate**, **Days Sales of Inventory (DSI)**, and **Average Inventory Value**.

---

## 🛠️ Technical Stack

* **Database Engine:** MySQL / PostgreSQL
* **Data Analytics & UI:** Python, Streamlit, Pandas, Matplotlib, NumPy
* **Core SQL Concepts:** 
  * Common Table Expressions (CTEs)
  * Advanced Window Functions (`LAG`, `NTILE`, `OVER`)
  * Data Normalization & ETL
  * Statistical SQL Functions (`STDDEV_SAMP`, `SQRT`)

---

## ⚙️ Setup & Execution

### 1. Database Initialization
Execute the `inventory_pipeline.sql` script in your SQL environment (e.g., MySQL Workbench or pgAdmin). The script handles table creation, data insertion, ROP estimation, and KPI view generation.

### 2. Run the Dashboard Locally
Ensure you have exported the final `kpi` and `SupplierPerformance` tables as `kpi_output.csv` and `supplier_performance.csv` into the project root.

Create a virtual environment and install the required dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install streamlit pandas matplotlib numpy
