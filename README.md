# Energy Intelligence: Household Electricity Consumption Analysis

## Project Overview

Energy Intelligence is a Data Analytics project focused on analysing household electricity consumption patterns using Python, SQL, and Power BI.

The project explores electricity usage over time, identifies consumption trends, analyses hourly and weekly patterns, and presents meaningful insights through an interactive Power BI dashboard.

## Project Objectives

- Clean and prepare raw electricity consumption data.
- Perform exploratory data analysis (EDA).
- Analyse electricity consumption using SQL.
- Identify daily, monthly, and hourly consumption patterns.
- Build an interactive Power BI dashboard.
- Present meaningful insights through data visualisation.

## Tools and Technologies

- **Python:** Data cleaning and exploratory data analysis.
- **Pandas, NumPy, Matplotlib:** Data processing and visualisation.
- **SQL:** Data querying and analytical operations.
- **Power BI:** Dashboard development and reporting.

## Dataset Description

The project uses the Individual Household Electric Power Consumption dataset.

The original dataset contains approximately 2.07 million records with electricity consumption measurements, including:

- Global Active Power
- Global Reactive Power
- Voltage
- Global Intensity
- Sub Metering 1, 2 and 3
- Date and Time

## Data Cleaning and Preparation

Data cleaning was performed using Python.

Key steps included:

- Handling missing values.
- Removing 25,979 records with all measurement values missing.
- Converting date and time columns into a timestamp.
- Preparing the cleaned dataset for further analysis.

**Final cleaned dataset:** 2,049,280 records.

## Exploratory Data Analysis

Exploratory analysis was performed to understand electricity consumption behaviour.

Key findings:

- Average daily energy consumption: 26.21 kWh.
- Highest daily consumption: 79.56 kWh.
- Lowest daily consumption: 4.17 kWh.
- Weekend consumption was generally higher than weekday consumption.
- Peak hourly active power occurred around 8 PM.

## SQL Analysis

SQL was used to perform additional analytical operations on the cleaned dataset.

Analysis included:

- Daily consumption analysis.
- High-consumption day identification.
- Advanced analytical queries.
- Consumption pattern investigation.

A total of 408 days recorded estimated daily consumption above 30 kWh.

## Power BI Dashboard

The Power BI dashboard contains two pages:

### Page 1 – Energy Intelligence
- Average Active Power
- Maximum Active Power
- Daily Energy Consumption Trend
- Average Active Power by Hour

### Page 2 – Consumption Patterns
- Average Daily Energy Consumption by Weekday
- Monthly Energy Consumption Trend
- Monthly Electricity Consumption by Sub-metering

## Dashboard Preview

### Energy Intelligence

![Energy Intelligence Dashboard](images/dashboard_overview.png)

### Consumption Patterns

![Consumption Patterns Dashboard](images/consumption_patterns.png)

## Key Insights

- Household electricity consumption varies across days and hours.
- Weekend average consumption is higher than weekday average consumption.
- Evening hours show higher active power usage.
- Daily and monthly analysis helps identify consumption trends.

## Project Structure

```text
Energy-Intelligence/
│
├── data/
├── images/
├── notebooks/
├── powerbi/
├── reports/
├── sql/
└── README.md
```

## Conclusion

This project demonstrates the application of Python, SQL, and Power BI in an end-to-end data analytics workflow, from raw data cleaning and exploration to analytical querying and interactive dashboard development.

It helped develop practical skills in data preparation, exploratory analysis, SQL querying, and data visualisation.
