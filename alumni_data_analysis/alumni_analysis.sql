-- ===============================================================================
-- Business Solutions Analyst Portfolio - University of Regina
-- Project: Alumni Engagement & Fundraising Data Analysis
-- Objective: Demonstrate data extraction, transformation, and segmentation 
--            skills typical of fundraising environments (like Raiser's Edge NXT).
-- ===============================================================================

-- 1. Identify Major Gift Prospects
-- Goal: Find highly engaged alumni who have a history of giving, but haven't 
-- given a major gift yet. We want to target them for a major gift campaign.
SELECT 
    a.Alumni_ID, 
    a.First_Name, 
    a.Last_Name, 
    a.Graduation_Year, 
    a.Faculty,
    a.Engagement_Score,
    COUNT(d.Donation_ID) AS Total_Donations,
    SUM(d.Amount) AS Lifetime_Giving,
    MAX(d.Donation_Date) AS Last_Gift_Date
FROM 
    alumni a
JOIN 
    donations d ON a.Alumni_ID = d.Alumni_ID
GROUP BY 
    a.Alumni_ID
HAVING 
    a.Engagement_Score > 75 
    AND SUM(d.Amount) > 1000 
    AND MAX(d.Amount) < 5000 -- Exclude those who already gave a major gift
ORDER BY 
    a.Engagement_Score DESC, Lifetime_Giving DESC;


-- 2. Lapsed Donor Segmentation (SYBUNT - Some Year But Unfortunately Not This)
-- Goal: Identify alumni who have donated in the past but not in the current year.
-- This segment needs a specific retention marketing strategy.
WITH LastDonation AS (
    SELECT 
        Alumni_ID, 
        MAX(Donation_Date) as Last_Gift_Date
    FROM donations
    GROUP BY Alumni_ID
)
SELECT 
    a.Alumni_ID,
    a.First_Name,
    a.Last_Name,
    a.Email,
    ld.Last_Gift_Date,
    DATEDIFF('month', ld.Last_Gift_Date, CURRENT_DATE) as Months_Since_Last_Gift
FROM 
    alumni a
JOIN 
    LastDonation ld ON a.Alumni_ID = ld.Alumni_ID
WHERE 
    ld.Last_Gift_Date < DATE(CURRENT_DATE, '-1 year') -- Adjust for specific DB dialect
ORDER BY 
    ld.Last_Gift_Date ASC;


-- 3. Faculty Campaign Performance Analysis
-- Goal: Analyze which faculties have the highest giving participation rate and 
-- average gift size to inform targeted faculty-specific campaigns.
WITH FacultyStats AS (
    SELECT 
        a.Faculty,
        COUNT(DISTINCT a.Alumni_ID) as Total_Alumni,
        COUNT(DISTINCT d.Alumni_ID) as Total_Donors,
        SUM(d.Amount) as Total_Raised
    FROM 
        alumni a
    LEFT JOIN 
        donations d ON a.Alumni_ID = d.Alumni_ID
    GROUP BY 
        a.Faculty
)
SELECT 
    Faculty,
    Total_Alumni,
    Total_Donors,
    ROUND(CAST(Total_Donors AS FLOAT) / Total_Alumni * 100, 2) AS Participation_Rate,
    Total_Raised,
    ROUND(Total_Raised / NULLIF(Total_Donors, 0), 2) AS Average_Gift_Per_Donor
FROM 
    FacultyStats
ORDER BY 
    Total_Raised DESC;


-- 4. Recent Graduates Acquisition List
-- Goal: Extract a list of recent graduates (last 5 years) for an email marketing 
-- campaign targeting first-time donors.
SELECT 
    Alumni_ID,
    First_Name,
    Last_Name,
    Email,
    Faculty,
    Graduation_Year
FROM 
    alumni
WHERE 
    Graduation_Year >= (strftime('%Y', 'now') - 5) -- SQLite syntax for 'now - 5 years'
    AND Alumni_ID NOT IN (SELECT Alumni_ID FROM donations)
ORDER BY 
    Graduation_Year DESC, Last_Name ASC;
