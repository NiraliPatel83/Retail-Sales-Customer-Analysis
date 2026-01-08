# 📊 Retail Sales & Customer Analysis

A comprehensive data analysis project analyzing retail transactions to calculate KPIs, segment customers using RFM analysis, and identify revenue trends.

## 🎯 Project Overview

This project performs end-to-end retail sales analysis using Python, delivering actionable business insights through data visualization and customer segmentation.

## 📁 Project Structure

```
Retail Sales Customer Analysis/
├── dataset/              # Data files (retail_transactions.csv)
├── notebooks/            # Jupyter notebooks for analysis
├── src/                  # Python source code files
├── visuals/              # Generated visualizations and charts
│   ├── additional_visualizations.py
│   ├── VISUALIZATION_GUIDE.md
│   └── *.png files
└── README.md
```

## 🔍 Key Features

- **Business KPIs Calculation**
  - Total Revenue
  - Average Order Value (AOV)
  - Customer Count

- **Revenue Analysis**
  - Revenue by Product Category
  - Regional Performance Analysis
  - Monthly Sales Trends

- **Customer Segmentation (RFM Analysis)**
  - Recency, Frequency, Monetary scoring
  - Customer segmentation (Low, Medium, High Value)
  - Customer behavior patterns

## 📈 Visualizations

The project generates 5 comprehensive visualizations:

1. **Customer Segments Distribution** - Customer count by value segment
2. **Revenue by Segment** - Revenue contribution analysis
3. **Regional Performance** - Geographic revenue and order comparison
4. **Category Performance Matrix** - Multi-metric product category analysis
5. **RFM Heatmap** - Customer engagement patterns

See [`visuals/VISUALIZATION_GUIDE.md`](visuals/VISUALIZATION_GUIDE.md) for detailed descriptions.

## 🛠️ Technologies Used

- **Python 3.13**
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Data visualization
- **seaborn** - Statistical data visualization

## 🚀 Getting Started

### Prerequisites

- Python 3.13+
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Retail-Sales-Customer-Analysis.git
cd Retail-Sales-Customer-Analysis
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
```

3. Install required packages:
```bash
pip install pandas numpy matplotlib seaborn
```

### Running the Analysis

**Run Jupyter Notebook:**
```bash
jupyter notebook notebooks/Project1_Customers__Behavior__Revenue__Analysis.ipynb
```

**Generate Visualizations:**
```bash
python visuals/additional_visualizations.py
```

## 📊 Sample Insights

- Total revenue trends and patterns
- Top-performing product categories (Electronics, Apparel)
- High-value customer identification using RFM segmentation
- Regional performance comparisons
- Customer engagement patterns

## 📝 Key Findings

- Identified customer segments for targeted marketing
- Revealed top revenue-generating regions
- Analyzed product category performance
- Tracked monthly revenue trends for forecasting

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

Your Name
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- Dataset source: Retail transactions data
- Inspired by real-world business analytics challenges
