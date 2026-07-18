-- =================================================================================
-- DIU Blended Learning Center (BLC) - Student Engagement Analysis
-- Author: [Your Name]
-- Description: SQL queries to identify at-risk students based on LMS engagement logs.
-- Target DB Schema: 
--      Table: blc_engagement_logs
--      Columns: Student_ID, Course_Name, Last_Login_Date, Course_Progress_Percent, Forum_Posts_Count
-- =================================================================================

-- 1. Identify "At-Risk" Students (No login in the last 21 days AND progress < 50%)
-- Business Value: Generates an immediate intervention list for academic advisors.
SELECT 
    Student_ID, 
    Course_Name, 
    Last_Login_Date, 
    Course_Progress_Percent
FROM blc_engagement_logs
WHERE Last_Login_Date <= date('now', '-21 days')
  AND Course_Progress_Percent < 50
ORDER BY Course_Progress_Percent ASC;

-- 2. Average Course Progress by Course Name
-- Business Value: Identifies if a specific course has a structural issue causing low progress across the board.
SELECT 
    Course_Name,
    COUNT(Student_ID) AS Total_Students,
    ROUND(AVG(Course_Progress_Percent), 2) AS Average_Progress,
    ROUND(AVG(Forum_Posts_Count), 2) AS Average_Forum_Participation
FROM blc_engagement_logs
GROUP BY Course_Name
ORDER BY Average_Progress ASC;

-- 3. Highly Engaged Students (Progress > 80% and High Forum Participation)
-- Business Value: Identifies potential peer mentors or candidates for advanced coursework.
SELECT 
    Student_ID, 
    Course_Name, 
    Course_Progress_Percent, 
    Forum_Posts_Count
FROM blc_engagement_logs
WHERE Course_Progress_Percent >= 80 
  AND Forum_Posts_Count >= 10
ORDER BY Forum_Posts_Count DESC;

-- 4. Correlation Check: Does Forum Participation Impact Progress?
-- Business Value: Provides evidence to faculty on whether they should mandate forum participation.
SELECT 
    CASE 
        WHEN Forum_Posts_Count = 0 THEN '0 Posts'
        WHEN Forum_Posts_Count BETWEEN 1 AND 5 THEN '1-5 Posts'
        ELSE '6+ Posts'
    END AS Participation_Level,
    COUNT(Student_ID) AS Student_Count,
    ROUND(AVG(Course_Progress_Percent), 2) AS Avg_Course_Progress
FROM blc_engagement_logs
GROUP BY Participation_Level
ORDER BY Avg_Course_Progress ASC;
