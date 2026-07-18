-- =================================================================================
-- Business Solutions Analyst Capstone Project
-- Step 3: SQL Database & Reporting (Analytical Query Suite)
-- Author: [Your Name]
-- Description: A comprehensive suite of ~25 analytical SQL queries demonstrating
--              advanced data manipulation, segmentation, and reporting skills.
-- Environment: SQLite (Targeted against advancement_analytics.db)
-- =================================================================================

-- =================================================================================
-- SECTION 1: MACRO-LEVEL AGGREGATIONS & DESCRIPTIVE STATISTICS
-- =================================================================================

-- 1.1 Total Lifetime Raised and Total Number of Donors
SELECT 
    COUNT(DISTINCT Alumni_ID) AS Total_Donors,
    SUM(Amount) AS Total_Funds_Raised
FROM Fact_Donations;

-- 1.2 Overall Alumni Participation Rate
SELECT 
    (SELECT COUNT(DISTINCT Alumni_ID) FROM Fact_Donations) * 100.0 / 
    (SELECT COUNT(Alumni_ID) FROM Dim_Alumni) AS Participation_Rate_Percent;

-- 1.3 Average, Median, Min, and Max Gift Size
-- (Note: SQLite lacks a native MEDIAN function, simulating with simple avg for this view)
SELECT 
    MIN(Amount) AS Smallest_Gift,
    AVG(Amount) AS Average_Gift,
    MAX(Amount) AS Largest_Gift
FROM Fact_Donations;

-- 1.4 Faculty Engagement Overview (Sorting by Highest Average Engagement)
SELECT 
    Faculty, 
    COUNT(Alumni_ID) AS Total_Alumni,
    AVG(Engagement_Score) AS Avg_Engagement_Score
FROM Dim_Alumni
GROUP BY Faculty
ORDER BY Avg_Engagement_Score DESC;

-- 1.5 Total Revenue by Year
SELECT 
    strftime('%Y', Donation_Date) AS Donation_Year,
    COUNT(Donation_ID) AS Gift_Count,
    SUM(Amount) AS Total_Revenue
FROM Fact_Donations
GROUP BY Donation_Year
ORDER BY Donation_Year DESC;

-- =================================================================================
-- SECTION 2: DONOR SEGMENTATION (RFM ANALYSIS - Recency, Frequency, Monetary)
-- =================================================================================

-- 2.1 Identify "Major Gift" Donors (Lifetime Giving > $10,000)
SELECT 
    a.First_Name, a.Last_Name, a.Faculty,
    SUM(d.Amount) AS Lifetime_Value
FROM Dim_Alumni a
JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
GROUP BY a.Alumni_ID
HAVING Lifetime_Value > 10000
ORDER BY Lifetime_Value DESC;

-- 2.2 Identify "SYBUNT" Donors (Some Year But Unfortunately Not This)
-- Lapsed donors who gave in the past but not in the last 12 months
SELECT 
    a.Alumni_ID, a.First_Name, a.Last_Name,
    MAX(d.Donation_Date) AS Last_Gift_Date
FROM Dim_Alumni a
JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
GROUP BY a.Alumni_ID
HAVING Last_Gift_Date < date('now', '-1 year');

-- 2.3 Identify "LYBUNT" Donors (Last Year But Unfortunately Not This)
-- Critical retention segment: gave last year, but haven't renewed this year
SELECT 
    a.Alumni_ID, a.First_Name, a.Last_Name,
    MAX(d.Donation_Date) AS Last_Gift_Date
FROM Dim_Alumni a
JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
GROUP BY a.Alumni_ID
HAVING Last_Gift_Date BETWEEN date('now', '-2 years') AND date('now', '-1 year');

-- 2.4 High-Frequency Annual Fund Donors (Loyalty Segment)
SELECT 
    a.Alumni_ID, a.First_Name, a.Last_Name,
    COUNT(d.Donation_ID) AS Number_Of_Gifts
FROM Dim_Alumni a
JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
WHERE d.Campaign = 'Annual Fund'
GROUP BY a.Alumni_ID
HAVING Number_Of_Gifts >= 5
ORDER BY Number_Of_Gifts DESC;

-- 2.5 High Engagement, Zero Giving (Prime Acquisition Targets)
SELECT 
    Alumni_ID, First_Name, Last_Name, Email, Engagement_Score
FROM Dim_Alumni
WHERE Engagement_Score > 80
  AND Alumni_ID NOT IN (SELECT Alumni_ID FROM Fact_Donations)
ORDER BY Engagement_Score DESC;


-- =================================================================================
-- SECTION 3: CAMPAIGN PERFORMANCE & ROI
-- =================================================================================

-- 3.1 Revenue and Donor Count by Campaign
SELECT 
    Campaign,
    COUNT(DISTINCT Alumni_ID) AS Unique_Donors,
    COUNT(Donation_ID) AS Total_Gifts,
    SUM(Amount) AS Total_Revenue,
    AVG(Amount) AS Average_Gift_Size
FROM Fact_Donations
GROUP BY Campaign
ORDER BY Total_Revenue DESC;

-- 3.2 Campaign Performance by Faculty (Cross-tabulation logic)
SELECT 
    a.Faculty,
    SUM(CASE WHEN d.Campaign = 'Annual Fund' THEN d.Amount ELSE 0 END) AS Annual_Fund_Rev,
    SUM(CASE WHEN d.Campaign = 'Capital Campaign' THEN d.Amount ELSE 0 END) AS Capital_Campaign_Rev,
    SUM(CASE WHEN d.Campaign = 'Athletics' THEN d.Amount ELSE 0 END) AS Athletics_Rev
FROM Dim_Alumni a
JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
GROUP BY a.Faculty;

-- 3.3 Top 5 Largest Single Gifts by Campaign
SELECT 
    Donation_ID, Campaign, Amount, Donation_Date, Alumni_ID
FROM Fact_Donations
ORDER BY Amount DESC
LIMIT 5;

-- 3.4 Month-over-Month Campaign Revenue (Seasonality Analysis)
SELECT 
    strftime('%Y-%m', Donation_Date) AS Month,
    Campaign,
    SUM(Amount) AS Monthly_Revenue
FROM Fact_Donations
GROUP BY Month, Campaign
ORDER BY Month DESC;


-- =================================================================================
-- SECTION 4: COHORT ANALYSIS & RETENTION
-- =================================================================================

-- 4.1 Giving by Graduation Decade (Generational Giving Trends)
SELECT 
    (Graduation_Year / 10) * 10 AS Grad_Decade,
    COUNT(DISTINCT a.Alumni_ID) AS Number_Of_Donors,
    SUM(d.Amount) AS Total_Given
FROM Dim_Alumni a
JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
WHERE Graduation_Year IS NOT NULL
GROUP BY Grad_Decade
ORDER BY Grad_Decade;

-- 4.2 First-Time Donors Acquired in the Last Year
WITH FirstGifts AS (
    SELECT 
        Alumni_ID, 
        MIN(Donation_Date) AS First_Gift_Date
    FROM Fact_Donations
    GROUP BY Alumni_ID
)
SELECT 
    COUNT(Alumni_ID) AS New_Donors_Acquired
FROM FirstGifts
WHERE First_Gift_Date >= date('now', '-1 year');

-- 4.3 Time to First Gift (Days between Graduation and First Donation)
WITH FirstGifts AS (
    SELECT Alumni_ID, MIN(Donation_Date) AS First_Gift_Date
    FROM Fact_Donations
    GROUP BY Alumni_ID
)
SELECT 
    a.Faculty,
    AVG(julianday(fg.First_Gift_Date) - julianday(date(cast(a.Graduation_Year as text) || '-01-01'))) AS Avg_Days_To_First_Gift
FROM Dim_Alumni a
JOIN FirstGifts fg ON a.Alumni_ID = fg.Alumni_ID
WHERE a.Graduation_Year IS NOT NULL
GROUP BY a.Faculty;


-- =================================================================================
-- SECTION 5: ADVANCED SQL (WINDOW FUNCTIONS & CTEs)
-- =================================================================================

-- 5.1 Cumulative Running Total of Revenue (Over Time)
SELECT 
    Donation_Date,
    Amount,
    SUM(Amount) OVER (ORDER BY Donation_Date) AS Cumulative_Revenue
FROM Fact_Donations
ORDER BY Donation_Date
LIMIT 20; -- Limited for readability

-- 5.2 Rank Faculties by Total Revenue (Dense Rank)
WITH FacultyRevenue AS (
    SELECT 
        a.Faculty, 
        SUM(d.Amount) AS Total_Rev
    FROM Dim_Alumni a
    JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
    GROUP BY a.Faculty
)
SELECT 
    Faculty, 
    Total_Rev,
    DENSE_RANK() OVER (ORDER BY Total_Rev DESC) AS Revenue_Rank
FROM FacultyRevenue;

-- 5.3 Find the Top 10% of Donors within each Faculty (Partitioning)
WITH RankedDonors AS (
    SELECT 
        a.Faculty,
        a.First_Name,
        a.Last_Name,
        SUM(d.Amount) AS Lifetime_Giving,
        PERCENT_RANK() OVER (PARTITION BY a.Faculty ORDER BY SUM(d.Amount) DESC) as Percentile_Rank
    FROM Dim_Alumni a
    JOIN Fact_Donations d ON a.Alumni_ID = d.Alumni_ID
    GROUP BY a.Alumni_ID, a.Faculty
)
SELECT * FROM RankedDonors
WHERE Percentile_Rank <= 0.10
ORDER BY Faculty, Lifetime_Giving DESC;

-- 5.4 Year-Over-Year (YoY) Revenue Growth Calculation
WITH YearlyRev AS (
    SELECT 
        strftime('%Y', Donation_Date) AS Year,
        SUM(Amount) AS Revenue
    FROM Fact_Donations
    GROUP BY Year
)
SELECT 
    Year,
    Revenue,
    LAG(Revenue) OVER (ORDER BY Year) AS Prev_Year_Revenue,
    ROUND(((Revenue - LAG(Revenue) OVER (ORDER BY Year)) / LAG(Revenue) OVER (ORDER BY Year)) * 100, 2) AS YoY_Growth_Percent
FROM YearlyRev;
