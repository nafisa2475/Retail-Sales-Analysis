# 📊 Retail Sales & Business Performance Dashboard

An interactive Data Analytics project that explores retail sales data, identifies business trends, and visualizes performance using Python, SQL, and Streamlit.

## 📌 Project Overview

This project analyses the Sample Superstore retail dataset to understand sales performance, profitability, customer segments, product categories, and regional performance.

The project includes data cleaning, SQL analysis, business insights, data visualization, and an interactive dashboard.

## 🎯 Project Objectives

- Analyse overall retail sales and profit.
- Identify the highest-performing product categories.
- Compare sales and profit across different regions.
- Analyse customer segment performance.
- Identify loss-making product sub-categories.
- Build an interactive dashboard with filters.

## 🛠️ Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Matplotlib
- Seaborn
- Streamlit

## 📂 Dataset Information

- Dataset: Sample Superstore
- Total Records After Cleaning: 9,976
- Total Columns: 13
- Currency: USD
- Original Dataset Source: GitHub (Preshita14)

## 📊 Key Performance Indicators

| Metric | Result |
|---|---:|
| Total Sales | $2,295,952.43 |
| Total Profit | $286,168.47 |
| Quantity Sold | 37,818 |
| Average Sales per Record | $230.15 |
| Average Discount | 15.6% |

## 📈 Business Analysis

The project analyses:

1. Sales and profit by category.
2. Sales and profit by region.
3. Sales and profit by customer segment.
4. Sales and profit by sub-category.
5. Loss-making product sub-categories.

## 💡 Key Business Insights

- Technology generates the highest sales and profit among the three categories.
- The West region leads in both sales and profit.
- Consumer customers contribute the highest sales and profit.
- Phones generate the highest sales among sub-categories.
- Copiers generate the highest profit among sub-categories.
- Tables, Bookcases, and Supplies generate negative profit.

## 📊 Interactive Dashboard Features

The Streamlit dashboard includes:

- Business performance KPI cards.
- Sales and profit charts.
- Category, region, and customer segment filters.
- Dynamic metric updates based on selected filters.
- Filtered record count.
- Key business insights.

## 📁 Project Structure

```text
Retail-Sales-Analysis/
│
├── data/
│   ├── sales_data.csv
│   ├── cleaned_sales_data.csv
│   └── sales.db
│
├── sql/
│   └── sales_analysis.sql
│
├── charts/
│   ├── sales_by_category.png
│   ├── profit_by_category.png
│   ├── sales_by_region.png
│   ├── profit_by_region.png
│   ├── sales_by_segment.png
│   └── profit_by_segment.png
│
├── inspect_data.py
├── analysis.py
├── app.py
└── README.md
```

## ▶️ How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/nafisa2475/Retail-Sales-Analysis.git
```

### 2. Open the Project Folder

```bash
cd Retail-Sales-Analysis
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run Data Analysis

```bash
python analysis.py
```

### 5. Launch the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 👩‍💻 Author

Created as a Data Analytics portfolio project to demonstrate practical skills in Python, SQL, data cleaning, data visualization, and dashboard development.
