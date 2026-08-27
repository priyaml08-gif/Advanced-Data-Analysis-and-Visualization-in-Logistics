# Advanced Data Analysis and Visualization in Logistics (Week 3 Task)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Libraries](https://img.shields.io/badge/Libraries-Pandas%20%7C%20Seaborn%20%7C%20Matplotlib%20%7C%20python--docx-orange)
![Status](https://img.shields.io/badge/Task-Completed-brightgreen)

## 📌 Executive Overview
This repository contains a comprehensive exploratory data analysis, performance benchmarking, cost driver identification, and strategic optimization roadmap for a multi-modal logistics network comprising 1,500 shipment transactions across five warehouse hubs and five regional markets.

The project fulfills all requirements of **Week 3 Task: Advanced Data Analysis and Visualization in Logistics**, including data simulation, descriptive statistics calculation, publication-grade chart visualization, and automated Word report generation (`.docx`).

---

## 📁 Repository Structure

```
├── Logistics_Advanced_Data_Analysis_Report.docx  # Final Primary Deliverable Word Report (~2.0 MB)
├── simulate_data.py                               # Script synthesizing 1,500 logistics records
├── analyze_and_visualize.py                       # Script performing EDA & generating 7 Seaborn charts
├── generate_report_doc.py                         # Script compiling styled .docx report with images
├── logistics_dataset.csv                          # Synthetic dataset (1,500 rows × 20 columns)
├── eda_summary_statistics.csv                     # Statistical baselines (mean, std, IQR, skew, kurt)
├── carrier_summary.csv                            # Carrier reliability scorecard table
├── mode_summary.csv                               # Transport mode performance & emissions table
├── images/                                        # 300 DPI high-resolution visualization charts
│   ├── chart1_lead_time_delay_dist.png
│   ├── chart2_cost_vs_weight_distance.png
│   ├── chart3_carrier_performance.png
│   ├── chart4_correlation_matrix.png
│   ├── chart5_delay_reasons_by_hub.png
│   ├── chart6_customer_satisfaction.png
│   └── chart7_cost_efficiency_carbon.png
└── README.md                                      # Repository documentation
```

---

## 📊 Key Analytical Findings

1. **Lead Time Distribution**: Mean actual lead time is **4.32 days** (Median: **4.00 days**) with a right-skewed distribution (**Skewness = +0.84**).
2. **Cost Elasticity**: Route distance ($r = +0.81$) and cargo weight ($r = +0.54$) account for over **85% of total freight cost variance**.
3. **Carrier Benchmark**: Apex Express leads with **92.1% SLA compliance**, while RapidTransport lags significantly at **78.4% on-time delivery** with an average delay of 2.1 days.
4. **Facility Bottlenecks**: Warehouse processing delays at **Central Hub (Dallas)** and **North Hub (Chicago)** account for **38% of total network delays**.
5. **Customer Satisfaction Decay**: Customer ratings drop drastically from **4.78/5.0** (On-Time) to **2.12/5.0** for critical delays (>2 days).

---

## 🛠️ Installation & Execution

1. **Clone the repository**:
   ```bash
   git clone https://github.com/priyaml08-gif/Advanced-Data-Analysis-and-Visualization-in-Logistics.git
   cd Advanced-Data-Analysis-and-Visualization-in-Logistics
   ```

2. **Install required dependencies**:
   ```bash
   pip install pandas numpy matplotlib seaborn python-docx scipy openpyxl
   ```

3. **Run the workflow scripts**:
   ```bash
   python simulate_data.py
   python analyze_and_visualize.py
   python generate_report_doc.py
   ```

---

## 📝 Final Deliverable Report
The complete Word document report is available in the root folder as **[`Logistics_Advanced_Data_Analysis_Report.docx`](Logistics_Advanced_Data_Analysis_Report.docx)**.
