import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import get_db_connection


connection = get_db_connection()
cursor = connection.cursor()

print("Connected to MySQL Successfully")


# ==========================================
# PERSONAL INFORMATION
# ==========================================

cursor.execute("""
INSERT INTO personal_info
(full_name, designation, location, email, github, linkedin)
VALUES
(%s,%s,%s,%s,%s,%s)
""", (

"Siddharth Kumar",
"Data Analyst | AI/LLM Analyst",
"Prayagraj, India",
"sid@email.com",
"https://github.com/sid",
"https://linkedin.com/in/sid"

))


# ==========================================
# PROFESSIONAL SUMMARY
# ==========================================

cursor.execute("""
INSERT INTO professional_summary
(summary,years_of_experience,projects_completed,dashboards_created,records_processed,ai_responses_reviewed)

VALUES
(%s,%s,%s,%s,%s,%s)
""", (

"""Data Analyst and AI/LLM Specialist with 2+ years of experience managing
1M+ relational database records, building Power BI dashboards,
and improving enterprise reporting through Python, SQL and AI.""" ,

2.5,
20,
190,
1000000,
10000

))


# ==========================================
# TECHNICAL SKILLS
# ==========================================

skills = [

("Programming","Python",95),
("Programming","SQL",95),
("Programming","JavaScript",60),

("Database","MySQL",95),
("Database","Microsoft SQL Server",90),

("Analytics","Power BI",95),
("Analytics","Excel",90),
("Analytics","EDA",95),

("AI & LLM","Prompt Engineering",95),
("AI & LLM","RLHF",90),
("AI & LLM","Hallucination Detection",90),

("Tools","Git",85),
("Tools","GitHub",85),
("Tools","VS Code",95)

]

for category,skill,proficiency in skills:

    cursor.execute("""

    INSERT INTO technical_skills
    (category,skill_name,proficiency)

    VALUES(%s,%s,%s)

    """,(category,skill,proficiency))


# ==========================================
# EXPERIENCE
# ==========================================

experience = [

(

"Innodata India Pvt. Ltd.",
"Analyst - AI/LLM",
"Noida, India",
"2025-12-01",
"2026-07-31",
0,

"""Optimized LLM pipeline accuracy by 45%.
Evaluated 10,000+ LLM outputs.
Created RLHF annotation guidelines.""" ,

"Python,Prompt Engineering,LLM,RLHF"

),

(

"Power Data Analytics",

"Data Analyst",

"New Delhi, India",

"2025-03-20",

"2025-11-30",

0,

"""Processed 1M+ database records.
Built 100+ Power BI dashboards.
Automated reporting.""" ,

"Python,SQL,Power BI,Excel"

),

(

"Vidhun Learnify",

"Data Analyst",

"Remote",

"2024-07-01",

"2025-02-20",

0,

"""Built 90+ dashboards.
Optimized SQL queries.
Developed Python analytics solutions.""" ,

"Power BI,SQL,Python"

)

]


for exp in experience:

    cursor.execute("""

    INSERT INTO experience

    (company_name,
    designation,
    location,
    start_date,
    end_date,
    currently_working,
    description,
    technologies)

    VALUES(%s,%s,%s,%s,%s,%s,%s,%s)

    """,exp)


# ==========================================
# EDUCATION
# ==========================================

cursor.execute("""

INSERT INTO education

(degree,specialization,institute,university,cgpa,start_year,end_year,location)

VALUES

(%s,%s,%s,%s,%s,%s,%s,%s)

""",(

"Bachelor of Technology",

"Computer Science and Engineering",

"I.K. Gujral Punjab Technical University",

"I.K. Gujral Punjab Technical University",

7.82,

2020,

2024,

"Kapurthala, Punjab"

))


# ==========================================
# PROJECTS
# ==========================================

projects = [

(

"Agriculture Production Optimization Engine",

"Machine Learning",

"Python,Pandas,NumPy,Seaborn",

"Jan 2024 - May 2024",

"https://github.com/sid/project1",

"",

"",

"""Predict crop production using machine learning."""

),

(

"Credit Card Financial Dashboard",

"Power BI",

"Power BI,SQL,MySQL",

"Sep 2023 - Nov 2023",

"https://github.com/sid/project2",

"",

"",

"""Interactive Power BI financial dashboard."""

)

]

for project in projects:

    cursor.execute("""

    INSERT INTO projects

    (title,
    category,
    technologies,
    duration,
    github_link,
    live_demo,
    image,
    description)

    VALUES(%s,%s,%s,%s,%s,%s,%s,%s)

    """,project)


# ==========================================
# CERTIFICATIONS
# ==========================================

certificates = [

("ChatGPT Complete Course","Udemy","2025-09-01"),
("Data, Data Everywhere","Coursera","2024-07-01"),
("Google Data Foundations","Coursera","2024-07-01")

]

for cert in certificates:

    cursor.execute("""

    INSERT INTO certifications

    (certificate_name,issuer,issue_date)

    VALUES(%s,%s,%s)

    """,cert)


# ==========================================
# CODING PROFILES
# ==========================================

profiles = [

("GitHub","sid","https://github.com/sid"),

("LeetCode","sid","https://leetcode.com/sid"),

("HackerRank","sid","https://hackerrank.com/sid")

]

for profile in profiles:

    cursor.execute("""

    INSERT INTO coding_profiles

    (platform,username,profile_url)

    VALUES(%s,%s,%s)

    """,profile)


# ==========================================
# ACHIEVEMENTS
# ==========================================

achievements = [

("Built 190+ Dashboards","Power BI and Excel"),

("Processed 1M+ Records","Python and SQL"),

("Evaluated 10000+ AI Responses","LLM Evaluation")

]

for achievement in achievements:

    cursor.execute("""

    INSERT INTO achievements

    (achievement_title,description)

    VALUES(%s,%s)

    """,achievement)


# ==========================================
# LANGUAGES
# ==========================================

languages = [

("English","Professional"),

("Hindi","Native")

]

for language in languages:

    cursor.execute("""

    INSERT INTO languages

    (language_name,proficiency)

    VALUES(%s,%s)

    """,language)


connection.commit()

cursor.close()

connection.close()

print("Portfolio data inserted successfully.")