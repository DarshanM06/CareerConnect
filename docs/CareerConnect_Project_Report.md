# CAREERCONNECT: STUDENT PLACEMENT AND RECRUITMENT INTELLIGENCE SYSTEM USING SALESFORCE CLOUD

**A Comprehensive Project Report Submitted in Partial Fulfillment of Academic Degree Requirements**

---

## 1. ABSTRACT

Campus recruitment drives in higher education institutions involve managing hundreds of student profiles, coordinating with multiple corporate recruiters, tracking diverse job requisitions with unique eligibility cutoffs, and scheduling multi-round interviews. Traditional placement cells rely on fragmented spreadsheets, email threads, and manual paper-based logs. This results in data discrepancies, communication bottlenecks, accidental eligibility violations, and lack of real-time placement analytics.

**CareerConnect** is an enterprise-grade cloud-based Student Placement and Recruitment Intelligence System engineered on the **Salesforce Cloud CRM platform**. The system delivers a unified, low-code/no-code digital architecture centered on five custom entities: *Students*, *Companies*, *Jobs*, *Applications*, and *Interviews*. By leveraging **Salesforce Flow Builder**, **Formula Fields**, **Role-Based Security**, and **Lightning Analytics**, CareerConnect automates candidate eligibility verification, triggers multi-channel recruitment alerts, auto-synchronizes placement outcomes, and computes a composite **100-Point Employability Score**. Real-time executive dashboards provide department chairs and placement officers with instant operational intelligence regarding company engagement, interview funnels, and student hiring ratios.

---

## 2. INTRODUCTION

The rapid evolution of modern higher education and corporate recruitment demands robust, transparent, and scalable technological infrastructure. College placement cells serve as the vital bridge between academic talent and industry demand. However, managing recruitment drives at scale presents complex challenges in data governance, workflow orchestration, and cross-stakeholder communication.

Salesforce CRM provides a cloud-native platform featuring high availability, multitenant security, enterprise workflow automation, and predictive analytics. By implementing CareerConnect on Salesforce Lightning Experience, academic institutions can transition from ad-hoc administrative tools to an enterprise customer-relationship and talent-management paradigm. Students gain clarity regarding their qualification status; corporate recruiters experience a streamlined hiring pipeline; and placement administrators obtain total visibility across all recruitment operations.

---

## 3. PROBLEM STATEMENT

Conventional placement processes suffer from significant structural deficiencies:
1. **Data Fragmentation**: Student resumes, academic grades, and internship certificates are scattered across personal drives, paper files, and disparate Google Sheets.
2. **Manual Eligibility Calculation**: Placement officers must manually cross-reference students' varying CGPAs against company-specific cutoff criteria, introducing human error and disputes.
3. **Communication Latency**: Interview scheduling, status updates, and feedback rounds are communicated through ad-hoc emails or notice boards, causing missed interviews.
4. **Lack of Lifecycle Synchronization**: When a student receives an offer, placement coordinators often fail to immediately update institutional records, leading to redundant applications and violations of institutional placement policies (e.g., "one student, one offer" rules).
5. **Absence of Centralized Intelligence**: Institutional leadership lacks real-time dashboards to analyze department placement trends, recruiter participation, or student skill gaps.

---

## 4. OBJECTIVES

The core objectives of the CareerConnect project are:
1. **Centralize Recruitment Operations**: Establish a single source of truth for student academic portfolios, company directories, job openings, and interview rounds.
2. **Automate Candidate Qualification**: Implement dynamic formula-based eligibility checking that compares student academic standing against job cutoff criteria in real time.
3. **Formulate Employability Scoring**: Design a balanced 100-point composite employability index incorporating academics, internship tenure, industry certifications, and technical projects.
4. **Streamline Process Workflows**: Deploy declarative Salesforce Flows to automate student placement status progression upon offer selection and deliver instant recruitment alerts.
5. **Empower Executive Decision-Making**: Deliver a Lightning Dashboard visualizing hiring conversion rates, department-wise placement distributions, and company demand trends.

---

## 5. EXISTING SYSTEM VS. PROPOSED SYSTEM

| Parameter | Existing System (Spreadsheets / Manual) | Proposed System (CareerConnect on Salesforce) |
| :--- | :--- | :--- |
| **Data Storage** | Disconnected spreadsheets, desktop files, paper | Unified Cloud Database on Salesforce multi-tenant platform |
| **Eligibility Check** | Manual comparison by placement coordinators | Real-time automated formula & flow evaluation |
| **Status Updates** | Manual copy-pasting across disparate sheets | Event-driven Record-Triggered Flows with immediate sync |
| **Notifications** | Ad-hoc emails with risk of missed delivery | Automated Chatter alerts & Salesforce Notifications |
| **Data Integrity** | High risk of duplicate or overwritten data | Strict field validation, unique constraints & relationship rules |
| **Analytics** | Static charts manually created in Excel | Dynamic, real-time Salesforce Lightning Dashboards |
| **Audit & History** | No field audit trail or accountability | Built-in Salesforce Field History Tracking & user auditing |

---

## 6. PROPOSED SYSTEM ARCHITECTURE

CareerConnect employs a 3-tier cloud architecture built entirely within the Salesforce Lightning ecosystem:

```mermaid
flowchart TD
    subgraph UI_Layer["1. Presentation Layer (Lightning Experience)"]
        A["CareerConnect Lightning App"]
        B["Student & Job Record Pages"]
        C["Placement Intelligence Dashboard"]
    end

    subgraph Business_Layer["2. Logic & Automation Layer"]
        D["Employability Scoring Formula Engine"]
        E["Flow 1: Application Status Automation"]
        F["Flow 2: New Application Notification"]
        G["Flow 3: Job Eligibility Tracking"]
        H["Permission Sets & Object Security"]
    end

    subgraph Data_Layer["3. Salesforce Cloud Database Layer"]
        I[("Student__c")]
        J[("Company__c")]
        K[("Job__c")]
        L[("Application__c")]
        M[("Interview__c")]
    end

    UI_Layer --> Business_Layer
    Business_Layer --> Data_Layer
```

---

## 7. SOFTWARE AND HARDWARE REQUIREMENTS

### Software Requirements
- **Cloud Platform**: Salesforce CRM (Developer Edition / Enterprise Edition / Sandbox)
- **User Interface**: Salesforce Lightning Experience
- **Automation Engine**: Salesforce Flow Builder (API Version 62.0)
- **Development & Deployment**: Salesforce CLI (`sf` / `sfdx`), Visual Studio Code with Salesforce Extension Pack
- **Integration & Tooling (Optional)**: Python 3.10+ (`requirements.txt` with `simple-salesforce`, `pandas`, `requests`, `python-dotenv`) for automated REST API seeding and data ETL
- **Client Browser**: Google Chrome, Mozilla Firefox, or Microsoft Edge (modern Chromium-based browser)

### Hardware Requirements (Client Side)
- **Processor**: Intel Core i3 / AMD Ryzen 3 or higher
- **Memory (RAM)**: 4 GB minimum (8 GB recommended)
- **Disk Space**: Minimal (cloud-hosted; requires standard web browser footprint)
- **Network Connectivity**: Stable broadband internet connection (1 Mbps minimum)

---

## 8. DATA MODEL AND RELATIONSHIPS

The data architecture comprises five custom objects interconnected via relational lookups:

```mermaid
erDiagram
    STUDENT ||--o{ APPLICATION : "1 : N"
    COMPANY ||--o{ JOB : "1 : N"
    JOB ||--o{ APPLICATION : "1 : N"
    APPLICATION ||--o{ INTERVIEW : "1 : N"

    STUDENT {
        Id Student_ID PK
        Text Name "Student Name"
        Email Email "Institutional Email"
        Picklist Department "CSE, IT, ECE, Mech, Civil"
        Number CGPA "0.00 - 10.00"
        Formula Employability_Score "0 - 100 Points"
        Picklist Placement_Status "Not Applied, In Progress, Placed"
    }

    COMPANY {
        Id Company_ID PK
        Text Name "Company Name"
        Picklist Industry "Tech, SaaS, FinTech, Consulting"
        Text Location "Corporate City"
    }

    JOB {
        Id Job_Code PK
        Text Name "Job Title"
        Lookup Company_FK "Parent Company"
        Number Minimum_CGPA "Cutoff Criterion"
        Currency Package "Annual CTC"
        Picklist Job_Status "Open, Closed, In Progress"
    }

    APPLICATION {
        Id Application_Number PK
        Lookup Student_FK "Applying Student"
        Lookup Job_FK "Target Job"
        Formula Eligibility_Status "Eligible / Not Eligible"
        Picklist Application_Status "Applied, Shortlisted, Selected"
    }

    INTERVIEW {
        Id Interview_ID PK
        Lookup Application_FK "Parent Application"
        Picklist Interview_Round "OA, Tech, HR"
        Picklist Result "Scheduled, Passed, Failed"
        LongText Feedback "Evaluator Notes"
    }
```

---

## 9. IMPLEMENTATION DETAILS

### 9.1 Employability Score Engine
To assess student career readiness, CareerConnect implements an illustrative composite scoring engine:

$$\text{Score} = \text{Academics (40)} + \text{Internship (20)} + \text{Certifications (20)} + \text{Projects (20)}$$

- **Academic Component (Max 40)**: Proportionate to CGPA out of 10.
- **Internship Component (Max 20)**: Evaluates tenure ($\ge 6\text{ months} = 20\text{ pts}$, $\ge 3\text{ months} = 15\text{ pts}$, $\ge 1\text{ month} = 10\text{ pts}$).
- **Certifications Component (Max 20)**: Awards 10 points per verified credential (capped at 2 certifications).
- **Projects Component (Max 20)**: Awards 5 points per technical project (capped at 4 projects).

The formula utilizes `BLANKVALUE` guards to guarantee zero-fault evaluation when profiles are partially populated.

---

## 10. SALESFORCE FLOW AUTOMATION DIAGRAMS

### Flow 1: Application Status Automation
```mermaid
flowchart TD
    Start(["Record Updated on Application__c"]) --> Decision{"Is Application_Status__c = 'Selected'?"}
    Decision -- Yes --> UpdateStudent["Update Related Student__c: Placement_Status__c = 'Placed'"]
    Decision -- No --> End(["End Flow"])
    UpdateStudent --> End
```

### Flow 2: New Application Notification
```mermaid
flowchart TD
    Start(["Record Created on Application__c"]) --> ChatterAction["Post to Chatter Feed: '📢 New Application APP-XXXX Received'"]
    ChatterAction --> NotifyAdmin["Send Notification to Placement Coordinator Queue"]
    NotifyAdmin --> End(["End Flow"])
```

### Flow 3: Job Eligibility Tracking
```mermaid
flowchart TD
    Start(["Record Created on Application__c"]) --> GetRecords["Retrieve Student CGPA and Job Minimum CGPA"]
    GetRecords --> Compare{"Student CGPA >= Job Minimum CGPA?"}
    Compare -- Yes --> SetProgress["Update Student Placement Status to 'In Progress'"]
    Compare -- No --> SetRejected["Update Application Status to 'Rejected'"]
    SetProgress --> End(["End Flow"])
    SetRejected --> End
```

---

## 11. USER INTERFACE & LIGHTNING APP BUILDER

The user experience is encapsulated within the **CareerConnect** Lightning App:
- **Corporate Visual Identity**: Professional Deep Corporate Blue header (`#004B87`) and cloud-neutral styling.
- **Intuitive Tab Navigation**: One-click access to *Home*, *Students*, *Companies*, *Jobs*, *Applications*, *Interviews*, *Reports*, and *Dashboards*.
- **Role-Based Record Pages**: Highlight panels summarize key metrics (CGPA, Employability Score, Eligibility, Package LPA) at the top of every record.
- **Contextual Related Lists**: When inspecting a Company record, recruiters can view all active Jobs; when viewing an Application, evaluators can inspect past and upcoming Interview rounds directly.

---

## 12. REPORTS AND DASHBOARD

The **CareerConnect – Placement Intelligence Dashboard** comprises seven high-impact analytical components:
1. **Total Registered Students (Metric)**: Real-time count of talent pool.
2. **Total Applications Submitted (Metric)**: Aggregated candidate interest across drives.
3. **Average Employability Score (Metric)**: Institutional quality benchmark.
4. **Applications by Status Stage (Donut Chart)**: Visualizing candidates in Applied, Shortlisted, Interviewing, Selected, and Rejected stages.
5. **Department-Wise Placement Breakdown (Grouped Bar Chart)**: Comparing Placed vs. In-Progress students across CSE, IT, ECE, Mech, and Civil.
6. **Average Employability Score by Department (Column Chart)**: Identifying technical strengths across departments.
7. **Applications in Pipeline (Summary Metric)**: Active recruitment volume.

---

## 13. TESTING AND VERIFICATION MATRIX

Nine comprehensive operational scenarios were validated using the automated test suite (`scripts/test_automations.apex`):

| Test Case | Scenario Description | Expected Outcome | Actual Result | Status |
| :---: | :--- | :--- | :--- | :---: |
| **TC-01** | Student Profile Creation | Student created; Employability Score computed via formula | Score computed accurately (e.g. 95.40/100) | **PASS** |
| **TC-02** | Company Registration | Company record generated with auto-number `CMP-XXX` | Record `CMP-101` created | **PASS** |
| **TC-03** | Job Requisition Publishing | Job created with cutoff CGPA & Package | Linked to Company; cutoff set to 7.50 | **PASS** |
| **TC-04** | Candidate Application | Application generated with auto-number `APP-XXXXX` | Record `APP-00001` created | **PASS** |
| **TC-05** | Real-Time Eligibility Check | Dynamic formula checks CGPA vs. Job cutoff | Eligible for CGPA 8.85 vs 7.50; Ineligible for 6.40 vs 6.80 | **PASS** |
| **TC-06** | Application Status Update | Update Application to `Selected` | Status changed successfully | **PASS** |
| **TC-07** | Placement Sync Automation | Student's Placement Status automatically flips to `Placed` | Student status verified as `Placed` | **PASS** |
| **TC-08** | Admin Alert Dispatch | Chatter alert triggered without hardcoded email | Alert posted to record feed | **PASS** |
| **TC-09** | Dashboard Data Aggregation | Live report components reflect new records | Real-time counts synchronized | **PASS** |

---

## 14. ADVANTAGES

1. **Zero-Code / Low-Code Maintenance**: Built using declarative tools (Objects, Fields, Flows, Dashboards), minimizing long-term software maintenance costs.
2. **Elimination of Human Error**: Automated formula evaluation guarantees that no ineligible candidate slips through eligibility cutoffs.
3. **Real-Time Transparency**: All recruitment participants—students, placement officers, and recruiters—operate on synchronized cloud records.
4. **Multi-Tenant Scalability & Enterprise Security**: Inherits Salesforce's SOC2/ISO27001-certified cloud infrastructure, field-level security, and audit trails.
5. **Instant Data Export & Reporting**: Placement officers can generate accreditation-compliant reports (for NBA, NAAC, or NIRF) with one click.

---

## 15. LIMITATIONS

1. **Internet Dependency**: As a native cloud CRM solution, CareerConnect requires internet connectivity to access the Salesforce instance.
2. **Illustrative Employability Model**: The 100-point employability scoring algorithm is an illustrative benchmark model based on quantitative inputs and does not account for qualitative interpersonal interview performance.
3. **Storage Quotas**: Free Salesforce Developer Edition orgs provide limited data storage (5 MB data / 20 MB file storage), suitable for academic prototypes but requiring standard enterprise licensing for campus-wide production rollout.

---

## 16. FUTURE SCOPE

1. **Experience Cloud Student & Recruiter Portal**: Deploy Salesforce Experience Cloud to allow students to log in from their phones and enable external HR teams to schedule interviews directly.
2. **Salesforce Einstein AI Integration**: Leverage predictive AI to recommend optimal job matches based on students' skill tags and past hiring patterns.
3. **Automated WhatsApp / SMS Integrations**: Integrate Twilio or Salesforce Marketing Cloud to dispatch automated WhatsApp interview schedule reminders.
4. **Resume Parsing via OCR**: Incorporate document AI to automatically extract skills, certifications, and CGPA from uploaded PDF resumes into Student records.

---

## 17. CONCLUSION

The **CareerConnect** platform demonstrates how modern cloud CRM technologies can transform traditional, error-prone university placement operations into an automated, transparent, and data-driven ecosystem. By harnessing the declarative power of Salesforce Lightning Experience, Custom Objects, Record-Triggered Flows, Formula Engines, and Dynamic Dashboards, CareerConnect centralizes placement intelligence while eliminating manual administrative friction. The project serves as an ideal academic demonstration of enterprise cloud architecture, workflow automation, and real-time business intelligence.
