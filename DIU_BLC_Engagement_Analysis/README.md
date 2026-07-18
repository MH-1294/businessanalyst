# DIU BLC Student Engagement Analysis

**Role:** Business Solutions Analyst
**Domain:** EdTech & Learning Management Systems (LMS)

## Project Overview
This project highlights my experience working with the **Daffodil International University Blended Learning Center (DIU BLC)**. In a digital learning environment, tracking student engagement is critical for ensuring academic success and minimizing dropout rates. 

This repository contains a simulated data analysis workflow designed to identify "at-risk" students by querying raw LMS logs.

## The Business Problem
Faculty members often lack visibility into which students are quietly falling behind in online or blended courses until it is too late (e.g., after a failed midterm). By proactively mining LMS data (login frequency, course progress, forum participation), we can flag at-risk students for early academic intervention.

## The Solution (SQL Analytics)
I developed a suite of targeted SQL queries (`engagement_analysis.sql`) designed to run against the BLC backend database.

### Key Queries & Business Value:
1.  **Early Intervention Flagging:** Identifies students who haven't logged in for over 3 weeks AND have completed less than 50% of the coursework. This generates an actionable list for academic advisors.
2.  **Course Health Check:** Aggregates average progress by course. If a specific course has universally low progress, it signals to administration that the curriculum or pacing may need adjustment.
3.  **Participation Correlation:** Analyzes the relationship between forum posts and overall course progress, providing faculty with data-backed evidence on whether they should mandate forum participation.

## Files in this Project
*   `blc_engagement_logs.csv`: The simulated dataset of student LMS interactions.
*   `generate_blc_data.py`: The Python script used to synthesize the dataset (to ensure data privacy).
*   `engagement_analysis.sql`: The SQL queries used to extract actionable insights.
