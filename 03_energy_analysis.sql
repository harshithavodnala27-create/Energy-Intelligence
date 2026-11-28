

-- Query 1: View the first 10 records
SELECT *
FROM reliable_daily_consumption
LIMIT 10;

-- Query 2: Find the 10 highest-consumption days
SELECT Date, Estimated_Daily_kWh
FROM reliable_daily_consumption
ORDER BY Estimated_Daily_kWh DESC
LIMIT 10;

-- Query 3: Monthly average daily consumption
SELECT
    SUBSTR(Date, 1, 7) AS Month,
    ROUND(AVG(Estimated_Daily_kWh), 2) AS Average_Daily_Consumption_kWh
FROM reliable_daily_consumption
GROUP BY SUBSTR(Date, 1, 7)
ORDER BY Average_Daily_Consumption_kWh DESC
LIMIT 10;

-- Query 4: Days with consumption above 40 kWh
SELECT Date, Estimated_Daily_kWh
FROM reliable_daily_consumption
WHERE Estimated_Daily_kWh > 40
ORDER BY Estimated_Daily_kWh DESC;

-- Query 5: Overall consumption statistics
SELECT
    COUNT(*) AS Total_Days,
    ROUND(AVG(Estimated_Daily_kWh), 2) AS Average_Daily_Consumption_kWh,
    ROUND(MAX(Estimated_Daily_kWh), 2) AS Maximum_Daily_Consumption_kWh,
    ROUND(MIN(Estimated_Daily_kWh), 2) AS Minimum_Daily_Consumption_kWh
FROM reliable_daily_consumption;

-- Query 6: Yearly consumption analysis
SELECT
    SUBSTR(Date, 1, 4) AS Year,
    COUNT(*) AS Total_Days,
    ROUND(AVG(Estimated_Daily_kWh), 2) AS Average_Daily_Consumption_kWh,
    ROUND(MAX(Estimated_Daily_kWh), 2) AS Maximum_Daily_Consumption_kWh
FROM reliable_daily_consumption
GROUP BY SUBSTR(Date, 1, 4)
ORDER BY Average_Daily_Consumption_kWh DESC;