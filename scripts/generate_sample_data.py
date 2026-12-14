import os

DATA_DIR = r"c:\Users\Darshan\OneDrive\Desktop\CareerConnect\data"
os.makedirs(DATA_DIR, exist_ok=True)

def write_data(filename, content):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created data file: {filename}")

# ========================================================
# 1. CSV FILES
# ========================================================
companies_csv = """Name,Industry__c,Location__c,Website__c,Company_Size__c,Contact_Email__c,HR_Contact_Name__c
CloudTech Solutions,Cloud Computing & SaaS,Bengaluru,https://cloudtech-solutions.example.com,Enterprise (501-5000 employees),careers@cloudtech.example.com,Rajesh Verma
DataNova Analytics,Information Technology,Hyderabad,https://datanova.example.com,Mid-Size (51-500 employees),recruitment@datanova.example.com,Pooja Hegde
ApexGlobal Consulting,Management Consulting,Mumbai,https://apexglobal.example.com,Global MNC (5000+ employees),talent@apexglobal.example.com,Siddharth Sen
CyberNexus Systems,Cybersecurity,Pune,https://cybernexus.example.com,Mid-Size (51-500 employees),hr@cybernexus.example.com,Neha Kapoor"""
write_data("companies.csv", companies_csv)

jobs_csv = """Name,Company_Name,Minimum_CGPA__c,Required_Skills__c,Package__c,Package_LPA__c,Job_Location__c,Job_Status__c,Openings_Count__c
Associate Cloud Engineer,CloudTech Solutions,7.50,"AWS, Salesforce, Linux, Python, Docker",850000,8.50,Bengaluru,Open,5
Junior Data Analyst,DataNova Analytics,7.00,"SQL, Python, Tableau, Statistics, Excel",650000,6.50,Hyderabad,Open,4
Salesforce Developer Trainee,ApexGlobal Consulting,7.20,"Salesforce, Apex, SOQL, LWC, JavaScript",750000,7.50,Mumbai,Open,6
Frontend Software Engineer,DataNova Analytics,6.80,"JavaScript, React, HTML5, CSS3, REST APIs",600000,6.00,Remote,Open,3
Information Security Analyst,CyberNexus Systems,7.80,"Network Security, Linux, Python, Cryptography, SIEM",900000,9.00,Pune,Open,2"""
write_data("jobs.csv", jobs_csv)

students_csv = """Name,Email__c,Department__c,CGPA__c,Skills__c,Graduation_Year__c,Certifications__c,Certifications_Count__c,Internship_Experience__c,Internship_Experience_Months__c,Projects_Completed__c,Placement_Status__c
Aarav Sharma,aarav.sharma@example.edu,Computer Science & Engineering,8.85,"Java, Python, Salesforce, AWS, Git",2025,"Salesforce Certified Associate, AWS Cloud Practitioner",2,Yes,6,4,Placed
Ananya Iyer,ananya.iyer@example.edu,Information Technology,9.20,"Python, SQL, Tableau, Machine Learning, PowerBI",2025,"Google Data Analytics, IBM AI Engineering",2,Yes,4,3,In Progress
Rohan Patel,rohan.patel@example.edu,Computer Science & Engineering,7.60,"Salesforce, Apex, LWC, Java, JavaScript",2025,"Salesforce Platform Developer I",1,Yes,3,2,In Progress
Sneha Reddy,sneha.reddy@example.edu,Electronics & Communication,8.10,"C++, Python, Embedded Systems, IoT, Linux",2025,"Cisco Certified Network Associate (CCNA)",1,Yes,2,3,In Progress
Vikram Malhotra,vikram.malhotra@example.edu,Computer Science & Engineering,6.90,"JavaScript, React, Node.js, HTML5, CSS3",2025,"Meta Frontend Developer Professional Certificate",1,No,0,3,In Progress
Priya Nair,priya.nair@example.edu,Information Technology,8.45,"Network Security, Python, Linux, SIEM, Cryptography",2025,"CompTIA Security+, CEH Practical",2,Yes,6,4,Placed
Aditya Verma,aditya.verma@example.edu,Mechanical Engineering,7.15,"Python, SQL, Data Analysis, AutoCAD, MATLAB",2025,"None",0,Yes,2,2,In Progress
Ishita Mukherjee,ishita.mukherjee@example.edu,Electronics & Communication,7.90,"Java, SQL, Cloud Computing, Linux, OOP",2025,"AWS Certified Solutions Architect Associate",1,No,0,2,In Progress
Karan Singhania,karan.singhania@example.edu,Computer Science & Engineering,6.40,"HTML, CSS, JavaScript, Core Java",2025,"None",0,No,0,1,Not Applied
Meera Joshi,meera.joshi@example.edu,Information Technology,8.70,"Salesforce, Apex, SOQL, LWC, REST APIs",2025,"Salesforce Certified Administrator, Salesforce Associate",2,Yes,5,3,Placed"""
write_data("students.csv", students_csv)

applications_csv = """Student_Email,Job_Title,Application_Date__c,Application_Status__c
aarav.sharma@example.edu,Associate Cloud Engineer,2026-10-01,Selected
aarav.sharma@example.edu,Salesforce Developer Trainee,2026-10-05,Shortlisted
ananya.iyer@example.edu,Junior Data Analyst,2026-10-02,Interviewing
ananya.iyer@example.edu,Frontend Software Engineer,2026-10-06,Shortlisted
rohan.patel@example.edu,Salesforce Developer Trainee,2026-10-03,Interviewing
rohan.patel@example.edu,Associate Cloud Engineer,2026-10-08,Applied
sneha.reddy@example.edu,Associate Cloud Engineer,2026-10-04,Interviewing
sneha.reddy@example.edu,Information Security Analyst,2026-10-10,Applied
vikram.malhotra@example.edu,Frontend Software Engineer,2026-10-05,Interviewing
vikram.malhotra@example.edu,Junior Data Analyst,2026-10-11,Rejected
priya.nair@example.edu,Information Security Analyst,2026-10-02,Selected
aditya.verma@example.edu,Junior Data Analyst,2026-10-07,Applied
ishita.mukherjee@example.edu,Associate Cloud Engineer,2026-10-09,Applied
karan.singhania@example.edu,Frontend Software Engineer,2026-10-12,Rejected
meera.joshi@example.edu,Salesforce Developer Trainee,2026-10-03,Selected"""
write_data("applications.csv", applications_csv)

interviews_csv = """Student_Email,Job_Title,Interview_Date__c,Interview_Round__c,Result__c,Interviewer_Name__c,Feedback__c
aarav.sharma@example.edu,Associate Cloud Engineer,2026-10-15T10:00:00Z,Round 3 - System Design & Coding,Passed,Rajesh Verma,"Exceptional grasp of cloud architecture, distributed systems, and Apex triggers."
ananya.iyer@example.edu,Junior Data Analyst,2026-10-16T11:30:00Z,Round 2 - Technical Interview,Passed,Pooja Hegde,"Outstanding query optimization, statistical reasoning, and clear communication."
rohan.patel@example.edu,Salesforce Developer Trainee,2026-10-18T14:00:00Z,Round 2 - Technical Interview,Scheduled,Siddharth Sen,"Technical round scheduled focusing on Apex triggers, governor limits, and LWC."
vikram.malhotra@example.edu,Frontend Software Engineer,2026-10-17T15:00:00Z,Round 1 - Online Assessment,Passed,Technical Evaluator,"Scored 92% in React DOM, asynchronous state handling, and CSS grid layouts."
priya.nair@example.edu,Information Security Analyst,2026-10-19T16:30:00Z,Round 4 - HR & Culture Fit,Passed,Neha Kapoor,"Excellent alignment with core security values, analytical mindset, and leadership potential." """
write_data("interviews.csv", interviews_csv)

# ========================================================
# 2. AUTOMATED ANONYMOUS APEX SEED SCRIPT
# ========================================================
apex_seed = """/**
 * CareerConnect - Automated Demonstration Data Seeder Script
 * Run this script in Salesforce Developer Console (Debug -> Open Execute Anonymous Window)
 * or via Salesforce CLI: sf apex run -f data/insert_sample_data.apex
 */

// Step 1: Clean up existing CareerConnect records safely (optional)
List<Interview__c> existingInterviews = [SELECT Id FROM Interview__c LIMIT 100];
delete existingInterviews;
List<Application__c> existingApps = [SELECT Id FROM Application__c LIMIT 100];
delete existingApps;
List<Job__c> existingJobs = [SELECT Id FROM Job__c LIMIT 100];
delete existingJobs;
List<Company__c> existingCompanies = [SELECT Id FROM Company__c LIMIT 100];
delete existingCompanies;
List<Student__c> existingStudents = [SELECT Id FROM Student__c LIMIT 100];
delete existingStudents;

System.debug('--- Cleaned existing test records ---');

// Step 2: Insert 4 Companies
List<Company__c> companyList = new List<Company__c>{
    new Company__c(
        Name = 'CloudTech Solutions',
        Industry__c = 'Cloud Computing & SaaS',
        Location__c = 'Bengaluru',
        Website__c = 'https://cloudtech-solutions.example.com',
        Company_Size__c = 'Enterprise (501-5000 employees)',
        Contact_Email__c = 'careers@cloudtech.example.com',
        HR_Contact_Name__c = 'Rajesh Verma'
    ),
    new Company__c(
        Name = 'DataNova Analytics',
        Industry__c = 'Information Technology',
        Location__c = 'Hyderabad',
        Website__c = 'https://datanova.example.com',
        Company_Size__c = 'Mid-Size (51-500 employees)',
        Contact_Email__c = 'recruitment@datanova.example.com',
        HR_Contact_Name__c = 'Pooja Hegde'
    ),
    new Company__c(
        Name = 'ApexGlobal Consulting',
        Industry__c = 'Management Consulting',
        Location__c = 'Mumbai',
        Website__c = 'https://apexglobal.example.com',
        Company_Size__c = 'Global MNC (5000+ employees)',
        Contact_Email__c = 'talent@apexglobal.example.com',
        HR_Contact_Name__c = 'Siddharth Sen'
    ),
    new Company__c(
        Name = 'CyberNexus Systems',
        Industry__c = 'Cybersecurity',
        Location__c = 'Pune',
        Website__c = 'https://cybernexus.example.com',
        Company_Size__c = 'Mid-Size (51-500 employees)',
        Contact_Email__c = 'hr@cybernexus.example.com',
        HR_Contact_Name__c = 'Neha Kapoor'
    )
};
insert companyList;
System.debug('Inserted ' + companyList.size() + ' Companies.');

// Step 3: Insert 5 Job Openings
List<Job__c> jobList = new List<Job__c>{
    new Job__c(
        Name = 'Associate Cloud Engineer',
        Company__c = companyList[0].Id,
        Minimum_CGPA__c = 7.50,
        Required_Skills__c = 'AWS, Salesforce, Linux, Python, Docker',
        Package__c = 850000,
        Package_LPA__c = 8.50,
        Job_Location__c = 'Bengaluru',
        Job_Status__c = 'Open',
        Openings_Count__c = 5
    ),
    new Job__c(
        Name = 'Junior Data Analyst',
        Company__c = companyList[1].Id,
        Minimum_CGPA__c = 7.00,
        Required_Skills__c = 'SQL, Python, Tableau, Statistics, Excel',
        Package__c = 650000,
        Package_LPA__c = 6.50,
        Job_Location__c = 'Hyderabad',
        Job_Status__c = 'Open',
        Openings_Count__c = 4
    ),
    new Job__c(
        Name = 'Salesforce Developer Trainee',
        Company__c = companyList[2].Id,
        Minimum_CGPA__c = 7.20,
        Required_Skills__c = 'Salesforce, Apex, SOQL, LWC, JavaScript',
        Package__c = 750000,
        Package_LPA__c = 7.50,
        Job_Location__c = 'Mumbai',
        Job_Status__c = 'Open',
        Openings_Count__c = 6
    ),
    new Job__c(
        Name = 'Frontend Software Engineer',
        Company__c = companyList[1].Id,
        Minimum_CGPA__c = 6.80,
        Required_Skills__c = 'JavaScript, React, HTML5, CSS3, REST APIs',
        Package__c = 600000,
        Package_LPA__c = 6.00,
        Job_Location__c = 'Remote',
        Job_Status__c = 'Open',
        Openings_Count__c = 3
    ),
    new Job__c(
        Name = 'Information Security Analyst',
        Company__c = companyList[3].Id,
        Minimum_CGPA__c = 7.80,
        Required_Skills__c = 'Network Security, Linux, Python, Cryptography, SIEM',
        Package__c = 900000,
        Package_LPA__c = 9.00,
        Job_Location__c = 'Pune',
        Job_Status__c = 'Open',
        Openings_Count__c = 2
    )
};
insert jobList;
System.debug('Inserted ' + jobList.size() + ' Jobs.');

// Step 4: Insert 10 Students
List<Student__c> studentList = new List<Student__c>{
    new Student__c(
        Name = 'Aarav Sharma',
        Email__c = 'aarav.sharma@example.edu',
        Department__c = 'Computer Science & Engineering',
        CGPA__c = 8.85,
        Skills__c = 'Java, Python, Salesforce, AWS, Git',
        Graduation_Year__c = 2025,
        Certifications__c = 'Salesforce Certified Associate, AWS Cloud Practitioner',
        Certifications_Count__c = 2,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 6,
        Projects_Completed__c = 4,
        Placement_Status__c = 'Placed'
    ),
    new Student__c(
        Name = 'Ananya Iyer',
        Email__c = 'ananya.iyer@example.edu',
        Department__c = 'Information Technology',
        CGPA__c = 9.20,
        Skills__c = 'Python, SQL, Tableau, Machine Learning, PowerBI',
        Graduation_Year__c = 2025,
        Certifications__c = 'Google Data Analytics, IBM AI Engineering',
        Certifications_Count__c = 2,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 4,
        Projects_Completed__c = 3,
        Placement_Status__c = 'In Progress'
    ),
    new Student__c(
        Name = 'Rohan Patel',
        Email__c = 'rohan.patel@example.edu',
        Department__c = 'Computer Science & Engineering',
        CGPA__c = 7.60,
        Skills__c = 'Salesforce, Apex, LWC, Java, JavaScript',
        Graduation_Year__c = 2025,
        Certifications__c = 'Salesforce Platform Developer I',
        Certifications_Count__c = 1,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 3,
        Projects_Completed__c = 2,
        Placement_Status__c = 'In Progress'
    ),
    new Student__c(
        Name = 'Sneha Reddy',
        Email__c = 'sneha.reddy@example.edu',
        Department__c = 'Electronics & Communication',
        CGPA__c = 8.10,
        Skills__c = 'C++, Python, Embedded Systems, IoT, Linux',
        Graduation_Year__c = 2025,
        Certifications__c = 'Cisco Certified Network Associate (CCNA)',
        Certifications_Count__c = 1,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 2,
        Projects_Completed__c = 3,
        Placement_Status__c = 'In Progress'
    ),
    new Student__c(
        Name = 'Vikram Malhotra',
        Email__c = 'vikram.malhotra@example.edu',
        Department__c = 'Computer Science & Engineering',
        CGPA__c = 6.90,
        Skills__c = 'JavaScript, React, Node.js, HTML5, CSS3',
        Graduation_Year__c = 2025,
        Certifications__c = 'Meta Frontend Developer Professional Certificate',
        Certifications_Count__c = 1,
        Internship_Experience__c = 'No',
        Internship_Experience_Months__c = 0,
        Projects_Completed__c = 3,
        Placement_Status__c = 'In Progress'
    ),
    new Student__c(
        Name = 'Priya Nair',
        Email__c = 'priya.nair@example.edu',
        Department__c = 'Information Technology',
        CGPA__c = 8.45,
        Skills__c = 'Network Security, Python, Linux, SIEM, Cryptography',
        Graduation_Year__c = 2025,
        Certifications__c = 'CompTIA Security+, CEH Practical',
        Certifications_Count__c = 2,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 6,
        Projects_Completed__c = 4,
        Placement_Status__c = 'Placed'
    ),
    new Student__c(
        Name = 'Aditya Verma',
        Email__c = 'aditya.verma@example.edu',
        Department__c = 'Mechanical Engineering',
        CGPA__c = 7.15,
        Skills__c = 'Python, SQL, Data Analysis, AutoCAD, MATLAB',
        Graduation_Year__c = 2025,
        Certifications__c = 'None',
        Certifications_Count__c = 0,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 2,
        Projects_Completed__c = 2,
        Placement_Status__c = 'In Progress'
    ),
    new Student__c(
        Name = 'Ishita Mukherjee',
        Email__c = 'ishita.mukherjee@example.edu',
        Department__c = 'Electronics & Communication',
        CGPA__c = 7.90,
        Skills__c = 'Java, SQL, Cloud Computing, Linux, OOP',
        Graduation_Year__c = 2025,
        Certifications__c = 'AWS Certified Solutions Architect Associate',
        Certifications_Count__c = 1,
        Internship_Experience__c = 'No',
        Internship_Experience_Months__c = 0,
        Projects_Completed__c = 2,
        Placement_Status__c = 'In Progress'
    ),
    new Student__c(
        Name = 'Karan Singhania',
        Email__c = 'karan.singhania@example.edu',
        Department__c = 'Computer Science & Engineering',
        CGPA__c = 6.40,
        Skills__c = 'HTML, CSS, JavaScript, Core Java',
        Graduation_Year__c = 2025,
        Certifications__c = 'None',
        Certifications_Count__c = 0,
        Internship_Experience__c = 'No',
        Internship_Experience_Months__c = 0,
        Projects_Completed__c = 1,
        Placement_Status__c = 'Not Applied'
    ),
    new Student__c(
        Name = 'Meera Joshi',
        Email__c = 'meera.joshi@example.edu',
        Department__c = 'Information Technology',
        CGPA__c = 8.70,
        Skills__c = 'Salesforce, Apex, SOQL, LWC, REST APIs',
        Graduation_Year__c = 2025,
        Certifications__c = 'Salesforce Certified Administrator, Salesforce Associate',
        Certifications_Count__c = 2,
        Internship_Experience__c = 'Yes',
        Internship_Experience_Months__c = 5,
        Projects_Completed__c = 3,
        Placement_Status__c = 'Placed'
    )
};
insert studentList;
System.debug('Inserted ' + studentList.size() + ' Students.');

// Step 5: Insert 15 Applications
List<Application__c> appList = new List<Application__c>{
    new Application__c(Student__c = studentList[0].Id, Job__c = jobList[0].Id, Application_Date__c = Date.today().addDays(-20), Application_Status__c = 'Selected'),
    new Application__c(Student__c = studentList[0].Id, Job__c = jobList[2].Id, Application_Date__c = Date.today().addDays(-18), Application_Status__c = 'Shortlisted'),
    new Application__c(Student__c = studentList[1].Id, Job__c = jobList[1].Id, Application_Date__c = Date.today().addDays(-19), Application_Status__c = 'Interviewing'),
    new Application__c(Student__c = studentList[1].Id, Job__c = jobList[3].Id, Application_Date__c = Date.today().addDays(-15), Application_Status__c = 'Shortlisted'),
    new Application__c(Student__c = studentList[2].Id, Job__c = jobList[2].Id, Application_Date__c = Date.today().addDays(-17), Application_Status__c = 'Interviewing'),
    new Application__c(Student__c = studentList[2].Id, Job__c = jobList[0].Id, Application_Date__c = Date.today().addDays(-12), Application_Status__c = 'Applied'),
    new Application__c(Student__c = studentList[3].Id, Job__c = jobList[0].Id, Application_Date__c = Date.today().addDays(-16), Application_Status__c = 'Interviewing'),
    new Application__c(Student__c = studentList[3].Id, Job__c = jobList[4].Id, Application_Date__c = Date.today().addDays(-10), Application_Status__c = 'Applied'),
    new Application__c(Student__c = studentList[4].Id, Job__c = jobList[3].Id, Application_Date__c = Date.today().addDays(-14), Application_Status__c = 'Interviewing'),
    new Application__c(Student__c = studentList[4].Id, Job__c = jobList[1].Id, Application_Date__c = Date.today().addDays(-9),  Application_Status__c = 'Rejected'),
    new Application__c(Student__c = studentList[5].Id, Job__c = jobList[4].Id, Application_Date__c = Date.today().addDays(-19), Application_Status__c = 'Selected'),
    new Application__c(Student__c = studentList[6].Id, Job__c = jobList[1].Id, Application_Date__c = Date.today().addDays(-11), Application_Status__c = 'Applied'),
    new Application__c(Student__c = studentList[7].Id, Job__c = jobList[0].Id, Application_Date__c = Date.today().addDays(-8),  Application_Status__c = 'Applied'),
    new Application__c(Student__c = studentList[8].Id, Job__c = jobList[3].Id, Application_Date__c = Date.today().addDays(-7),  Application_Status__c = 'Rejected'),
    new Application__c(Student__c = studentList[9].Id, Job__c = jobList[2].Id, Application_Date__c = Date.today().addDays(-18), Application_Status__c = 'Selected')
};
insert appList;
System.debug('Inserted ' + appList.size() + ' Applications.');

// Step 6: Insert 5 Interviews
List<Interview__c> interviewList = new List<Interview__c>{
    new Interview__c(
        Application__c = appList[0].Id,
        Interview_Date__c = DateTime.now().addDays(-10),
        Interview_Round__c = 'Round 3 - System Design & Coding',
        Result__c = 'Passed',
        Interviewer_Name__c = 'Rajesh Verma',
        Feedback__c = 'Exceptional grasp of cloud architecture, distributed systems, and Apex triggers.'
    ),
    new Interview__c(
        Application__c = appList[2].Id,
        Interview_Date__c = DateTime.now().addDays(-8),
        Interview_Round__c = 'Round 2 - Technical Interview',
        Result__c = 'Passed',
        Interviewer_Name__c = 'Pooja Hegde',
        Feedback__c = 'Outstanding query optimization, statistical reasoning, and clear communication.'
    ),
    new Interview__c(
        Application__c = appList[4].Id,
        Interview_Date__c = DateTime.now().addDays(2),
        Interview_Round__c = 'Round 2 - Technical Interview',
        Result__c = 'Scheduled',
        Interviewer_Name__c = 'Siddharth Sen',
        Feedback__c = 'Technical round scheduled focusing on Apex triggers, governor limits, and LWC.'
    ),
    new Interview__c(
        Application__c = appList[8].Id,
        Interview_Date__c = DateTime.now().addDays(-5),
        Interview_Round__c = 'Round 1 - Online Assessment',
        Result__c = 'Passed',
        Interviewer_Name__c = 'Technical Evaluator',
        Feedback__c = 'Scored 92% in React DOM, asynchronous state handling, and CSS grid layouts.'
    ),
    new Interview__c(
        Application__c = appList[10].Id,
        Interview_Date__c = DateTime.now().addDays(-7),
        Interview_Round__c = 'Round 4 - HR & Culture Fit',
        Result__c = 'Passed',
        Interviewer_Name__c = 'Neha Kapoor',
        Feedback__c = 'Excellent alignment with core security values, analytical mindset, and leadership potential.'
    )
};
insert interviewList;
System.debug('Inserted ' + interviewList.size() + ' Interviews.');
System.debug('=== SUCCESS: CareerConnect Sample Data Created Successfully! ===');
"""
write_data("insert_sample_data.apex", apex_seed)

print("Sample data generation completed.")
