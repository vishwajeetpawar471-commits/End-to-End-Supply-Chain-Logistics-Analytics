# End-to-End Supply Chain & Logistics Performance Analytics

## Project Overview

This project analyzes supply chain and logistics performance using Python, MySQL, SQL, and Power BI.

The objective is to evaluate sales performance, profitability, delivery efficiency, shipping performance, and regional operations through data analysis and interactive dashboards.

## Tools & Technologies

- **Python:** Data cleaning, preprocessing, and analysis
- **Pandas:** Data manipulation
- **MySQL:** Data storage, validation, and SQL analysis
- **SQL:** Aggregations, joins, business KPIs, and performance analysis
- **Power BI:** Data visualization and interactive dashboards
- **VS Code:** Development environment

## Dataset

- Dataset: DataCo Supply Chain Dataset
- Raw records: 180,519
- Cleaned records: 180,519
- Raw columns: 52
- Cleaned SQL table columns: 24

## Project Workflow


## Project Architecture

```mermaid
flowchart TD
    A["DataCo Supply Chain Dataset<br/>Raw CSV"] 
    --> B["Python Data Processing"]

    B --> C["Data Cleaning<br/>data_cleaning.py"]
    C --> D["Data Quality Checks<br/>data_quality.py"]
    D --> E["ELT Pipeline<br/>ELT.py"]

    E --> F[("MySQL Database<br/>supply_chain_db")]

    F --> G["SQL Analysis & KPI Generation"]
    G --> H["Python Analysis & Export"]

    H --> I["Power BI Dashboard<br/>4 Report Pages"]

    I --> J["Business Insights<br/>Sales · Profitability · Region · Shipping"]

    style A fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    style F fill:#dcfce7,stroke:#16a34a,color:#14532d
    style I fill:#fef3c7,stroke:#d97706,color:#78350f
    style J fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
```

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Order Items | 180,519 |
| Total Orders | 65,752 |
| Total Customers | 20,652 |
| Total Quantity Sold | 384,079 |
| Total Sales | 36,784,734.31 |
| Total Profit | 3,966,902.97 |
| Profit Margin | 10.78% |
| Late Delivery Rate | 54.83% |
| Loss-Making Items | 33,784 |

*Financial values are shown in the dataset's original currency units.*

## Key Business Insights

### 1. Delivery Performance
- Overall late delivery rate is 54.83%.
- First Class has the highest status-based late delivery rate at 95.32%.
- Standard Class has the lowest rate among the four shipping modes at 38.07%.

### 2. Sales Performance
- Fishing is the highest-selling product category.
- Total sales are approximately 36.78 million.
- Monthly sales show a sharp decline from October 2017 onward.

### 3. Profitability
- Overall profit margin is 10.78%.
- 33,784 order items are loss-making.
- Total profit is approximately 3.97 million.

### 4. Regional Performance
- Western Europe and Central America are among the highest-sales regions.
- Central Africa has the highest regional late delivery rate in the analyzed results.

### 5. Shipping Performance
- First Class and Second Class show significantly higher late delivery rates than Standard Class.
- Actual shipping days should be compared with scheduled shipping days when evaluating delivery delays.

### Dashboard Screenshots

#### 1. Executive Overview
![Executive Overview](reports/dashboard_screenshots/Executive_Overview.png)

#### 2. Sales & Profitability
![Sales & Profitability](reports/dashboard_screenshots/Sales_Profitability.png)

#### 3. Regional Performance
![Regional Performance](reports/dashboard_screenshots/Regional_Performance.png)

#### 4. Shipping Performance
![Shipping Performance](reports/dashboard_screenshots/Shipping_Performance.png)

## Important Data Observation

Monthly sales and order-item counts decline sharply from October 2017 onward. Although the months have date coverage, the available analysis does not establish whether this represents a real business decline or a change in source-data coverage. Further investigation is required before drawing a business conclusion.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from raw data processing and SQL analysis to business intelligence reporting.

It highlights practical skills in data cleaning, database management, SQL querying, KPI development, business analysis, and Power BI visualization.

## Skills Demonstrated

- Data Cleaning
- Exploratory Data Analysis
- Python & Pandas
- MySQL
- SQL Business Analysis
- KPI Development
- Data Visualization
- Power BI Dashboard Development
- Supply Chain Analytics
