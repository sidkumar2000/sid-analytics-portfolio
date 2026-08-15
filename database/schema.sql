-- =====================================
-- PERSONAL INFORMATION
-- =====================================

CREATE TABLE personal_info (

    id INT AUTO_INCREMENT PRIMARY KEY,

    full_name VARCHAR(150) NOT NULL,

    designation VARCHAR(150),

    location VARCHAR(150),

    email VARCHAR(150),

    phone VARCHAR(20),

    github VARCHAR(255),

    linkedin VARCHAR(255),

    portfolio VARCHAR(255),

    profile_image VARCHAR(255),

    resume_path VARCHAR(255),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP

);

-- =====================================
-- PROFESSIONAL SUMMARY
-- =====================================

CREATE TABLE professional_summary (

    id INT AUTO_INCREMENT PRIMARY KEY,

    summary TEXT NOT NULL,

    years_of_experience DECIMAL(3,1),

    projects_completed INT,

    dashboards_created INT,

    records_processed BIGINT,

    ai_responses_reviewed INT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- =====================================
-- TECHNICAL SKILLS
-- =====================================

CREATE TABLE technical_skills (

    skill_id INT AUTO_INCREMENT PRIMARY KEY,

    category VARCHAR(100),

    skill_name VARCHAR(150),

    proficiency INT,

    display_order INT

);

-- =====================================
-- EXPERIENCE
-- =====================================

CREATE TABLE experience (

    experience_id INT AUTO_INCREMENT PRIMARY KEY,

    company_name VARCHAR(200),

    company_logo VARCHAR(255),

    designation VARCHAR(150),

    employment_type VARCHAR(100),

    location VARCHAR(150),

    start_date DATE,

    end_date DATE,

    currently_working BOOLEAN DEFAULT FALSE,

    description TEXT,

    technologies TEXT,

    achievements TEXT

);

-- =====================================
-- PROJECTS
-- =====================================

CREATE TABLE projects (

    project_id INT AUTO_INCREMENT PRIMARY KEY,

    title VARCHAR(250),

    category VARCHAR(100),

    technologies TEXT,

    duration VARCHAR(100),

    github_link VARCHAR(255),

    live_demo VARCHAR(255),

    image VARCHAR(255),

    description TEXT,

    business_problem TEXT,

    solution TEXT,

    key_features TEXT,

    learnings TEXT,

    display_order INT

);

-- =====================================
-- EDUCATION
-- =====================================

CREATE TABLE education (

    education_id INT AUTO_INCREMENT PRIMARY KEY,

    degree VARCHAR(200),

    specialization VARCHAR(200),

    institute VARCHAR(250),

    university VARCHAR(250),

    cgpa DECIMAL(4,2),

    start_year YEAR,

    end_year YEAR,

    location VARCHAR(150)

);

-- =====================================
-- CERTIFICATIONS
-- =====================================

CREATE TABLE certifications (

    certificate_id INT AUTO_INCREMENT PRIMARY KEY,

    certificate_name VARCHAR(250),

    issuer VARCHAR(200),

    issue_date DATE,

    credential_id VARCHAR(150),

    certificate_url VARCHAR(255),

    certificate_image VARCHAR(255)

);

-- =====================================
-- CODING PROFILES
-- =====================================

CREATE TABLE coding_profiles (

    profile_id INT AUTO_INCREMENT PRIMARY KEY,

    platform VARCHAR(100),

    username VARCHAR(100),

    profile_url VARCHAR(255),

    badge VARCHAR(100),

    display_order INT

);

-- =====================================
-- ACHIEVEMENTS
-- =====================================

CREATE TABLE achievements (

    achievement_id INT AUTO_INCREMENT PRIMARY KEY,

    achievement_title VARCHAR(250),

    description TEXT,

    achievement_date DATE

);

-- =====================================
-- LANGUAGES
-- =====================================

CREATE TABLE languages (

    language_id INT AUTO_INCREMENT PRIMARY KEY,

    language_name VARCHAR(100),

    proficiency VARCHAR(50)

);

-- =====================================
-- CONTACT MESSAGES
-- =====================================

CREATE TABLE contact_messages (

    message_id INT AUTO_INCREMENT PRIMARY KEY,

    full_name VARCHAR(150),

    email VARCHAR(150),

    subject VARCHAR(250),

    message TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    is_read BOOLEAN DEFAULT FALSE

);

-- =====================================
-- VISITOR LOGS
-- =====================================

CREATE TABLE visitor_logs (

    visitor_id INT AUTO_INCREMENT PRIMARY KEY,

    ip_address VARCHAR(100),

    browser VARCHAR(255),

    operating_system VARCHAR(100),

    device VARCHAR(100),

    visited_page VARCHAR(255),

    visit_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- =====================================
-- ADMIN USERS
-- =====================================

CREATE TABLE admin_users (

    admin_id INT AUTO_INCREMENT PRIMARY KEY,

    full_name VARCHAR(150),

    email VARCHAR(150) UNIQUE,

    password VARCHAR(255),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- ==========================================
-- ADMIN USERS
-- ==========================================

CREATE TABLE IF NOT EXISTS admin_users (

    admin_id INT AUTO_INCREMENT PRIMARY KEY,

    username VARCHAR(100) NOT NULL UNIQUE,

    password_hash VARCHAR(255) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);