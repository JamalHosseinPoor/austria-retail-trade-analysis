# Austria Retail Trade Analysis

## Project Overview

This project is an end-to-end Data Science project focused on analyzing retail trade trends in Austria using real-world statistical data from **Eurostat**.

The project demonstrates how to collect data from a public API, process and clean it using Python, store it in MongoDB, perform statistical analysis, and generate visualizations.

## Technologies & Tools

- **Python** – Main programming language
- **Eurostat API** – Data acquisition
- **Pandas** – Data manipulation and analysis
- **MongoDB** – NoSQL data storage
- **Matplotlib** – Data visualization
- **Git & GitHub** – Version control

## Data Source

- Source: Eurostat
- Dataset: `sts_trtu_m`
- Country: Austria (`AT`)
- Data coverage: Starting from January 2023

Eurostat provides official statistical data used to analyze retail trade developments over time.

## Project Workflow

The project follows a structured data processing pipeline:

1. **Data Acquisition**
   - Retrieve retail trade data from the Eurostat API.
   - Load the API response into a Pandas DataFrame.

2. **Data Cleaning**
   - Prepare the dataset for analysis.
   - Handle missing or inconsistent values.
   - Organize data into an analysis-ready format.

3. **Data Storage**
   - Connect to MongoDB.
   - Store processed data in a MongoDB collection.
   - Retrieve stored records for further processing.

4. **Data Analysis**
   - Calculate descriptive statistics.
   - Analyze month-over-month (MoM) changes.
   - Calculate year-over-year (YoY) changes.
   - Identify the highest and lowest performing months.
   - Examine recent retail trade performance.

5. **Data Visualization**
   - Generate time-series visualizations.
   - Visualize monthly growth.
   - Visualize yearly growth.

6. **Data Export**
   - Export processed datasets and analytical results into CSV files.

## Project Structure

```text
austria-retail-trade-analysis/
│
├── main.py
├── api_data.py
├── mongodb.py
├── data_cleaning.py
├── data_analysis.py
├── data_export.py
├── visualization.py
│
├── data/
├── output/
├── reports/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Generated Outputs

The project generates analytical datasets and visualizations, including:

### CSV Reports
- `eurostat_sales.csv`
- `austria_retail_sales.csv`
- `austria_retail_analysis.csv`
- `summary_statistics.csv`
- `recent_performance.csv`

### Visualizations
- `retail_index.png`
- `monthly_growth.png`
- `yearly_growth.png`

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/JamalHosseinPoor/austria-retail-trade-analysis.git
```

### 2. Navigate to the Project Directory

```bash
cd austria-retail-trade-analysis
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MongoDB

Make sure MongoDB is available and configure the database connection according to the project's MongoDB configuration.

### 7. Run the Project

```bash
python main.py
```

## Key Learning Objectives

This project demonstrates practical experience with:

- Working with REST APIs and JSON data.
- Data extraction and transformation.
- Data cleaning using Pandas.
- NoSQL database integration with MongoDB.
- Statistical analysis and time-series calculations.
- Data visualization using Matplotlib.
- Building a modular Python application.
- Version control using Git and GitHub.

## Author

**Jamal Hossein Poor**

PhD in Computer Mathematics

GitHub: [JamalHosseinPoor](https://github.com/JamalHosseinPoor)

---

*This project was developed as part of a Data Science learning journey, with a focus on practical Python programming and real-world data analysis.*