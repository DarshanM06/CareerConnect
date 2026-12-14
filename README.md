# CareerConnect – Student Placement & Recruitment Intelligence System

[![Salesforce](https://img.shields.io/badge/Platform-Salesforce%20Cloud-00A1E0?logo=salesforce)](https://salesforce.com)
[![Salesforce DX](https://img.shields.io/badge/Architecture-Salesforce%20DX-004B87)](https://developer.salesforce.com)
[![Flow Builder](https://img.shields.io/badge/Automation-Flow%20Builder-0176D3)](https://trailhead.salesforce.com)

> A cloud-based campus placement and recruitment intelligence system engineered on the **Salesforce Cloud CRM** platform. Developed with declarative low-code/no-code architecture, event-driven Record-Triggered Flows, robust formula scoring engines, and real-time executive Lightning Dashboards.

---

## 1. Project Overview

**CareerConnect** solves the data fragmentation, manual qualification overhead, and communication latency of college placement cells by establishing a unified cloud CRM architecture for:
- **Student Profiles & Career Portfolios**: Comprehensive tracking of academics, skills, certifications, and internships.
- **Company & Recruiter Directory**: Complete corporate profile management across industries.
- **Job Requisitions**: Publishing job openings with dynamic academic CGPA cutoffs and compensation packages.
- **Automated Candidate Applications**: Real-time cross-object candidate qualification checking.
- **Interview Scheduling Pipeline**: Multi-round evaluation tracking with feedback rubrics.
- **Employability Scoring Engine**: 100-point composite talent readiness index.
- **Placement Intelligence Dashboard**: Real-time operational visibility into department placement ratios and recruiter demand.

---

## 2. Technology Stack

- **Cloud Platform**: Salesforce CRM (Lightning Experience)
- **Data Model**: 5 Custom Objects (`Student__c`, `Company__c`, `Job__c`, `Application__c`, `Interview__c`)
- **Workflow Automation**: Salesforce Flow Builder (3 Record-Triggered Flows)
- **Business Logic**: Dynamic Formula Fields with defensive `BLANKVALUE` guards
- **Analytics & BI**: Salesforce Lightning Reports & Placement Intelligence Dashboard
- **Security & Access**: Custom Permission Sets (`CareerConnect_Administrator`)
- **Metadata Format**: Salesforce DX Source Format (API Version 62.0)

---

## 3. Data Model Architecture (ERD)

```mermaid
erDiagram
    STUDENT ||--o{ APPLICATION : "1 : N"
    COMPANY ||--o{ JOB : "1 : N"
    JOB ||--o{ APPLICATION : "1 : N"
    APPLICATION ||--o{ INTERVIEW : "1 : N"

    STUDENT {
        Id Id PK
        String Name "Student Full Name"
        AutoNumber Student_ID__c "STU-{0000}"
        Email Email__c "Official Email"
        Picklist Department__c "CSE, IT, ECE, Mech, Civil"
        Number CGPA__c "0.00 to 10.00"
        Formula Employability_Score__c "100-Point Score"
        Picklist Placement_Status__c "Not Applied, In Progress, Placed"
    }

    COMPANY {
        Id Id PK
        String Name "Company Name"
        AutoNumber Company_ID__c "CMP-{000}"
        Picklist Industry__c "IT, SaaS, FinTech, Consulting"
        String Location__c "Headquarters City"
    }

    JOB {
        Id Id PK
        String Name "Job Title"
        AutoNumber Job_Code__c "JOB-{000}"
        Lookup Company__c "Recruiting Employer"
        Number Minimum_CGPA__c "Eligibility Cutoff"
        Currency Package__c "Annual CTC"
        Picklist Job_Status__c "Open, In Progress, Closed"
    }

    APPLICATION {
        Id Id PK
        AutoNumber Name "APP-{00000}"
        Lookup Student__c "Candidate"
        Lookup Job__c "Target Requisition"
        Formula Eligibility_Status__c "Eligible / Not Eligible"
        Picklist Application_Status__c "Applied, Selected, Rejected"
    }

    INTERVIEW {
        Id Id PK
        AutoNumber Name "INT-{00000}"
        Lookup Application__c "Candidate Application"
        Picklist Interview_Round__c "OA, Tech, HR"
        Picklist Result__c "Scheduled, Passed, Failed"
        LongText Feedback__c "Evaluator Notes"
    }
```

---

## 4. Repository Structure

```
CareerConnect/
├── sfdx-project.json                     # Salesforce DX project definition
├── package.xml                           # Deployment manifest (API 62.0)
├── requirements.txt                      # Python dependencies (Salesforce REST API & data)
├── force-app/main/default/
│   ├── applications/                     # CareerConnect Lightning App
│   │   └── CareerConnect.app-meta.xml
│   ├── objects/                          # 5 Custom Objects & Fields
│   │   ├── Student__c/
│   │   ├── Company__c/
│   │   ├── Job__c/
│   │   ├── Application__c/
│   │   └── Interview__c/
│   ├── tabs/                             # Custom Object Tabs
│   ├── layouts/                          # Clean Page Layouts & Related Lists
│   ├── flows/                            # 3 Record-Triggered Flows
│   │   ├── Application_Status_Automation.flow-meta.xml
│   │   ├── New_Application_Notification.flow-meta.xml
│   │   └── Job_Eligibility_Tracking.flow-meta.xml
│   ├── permissionsets/                   # Administrator Permission Set
│   ├── reports/                          # Summary Reports
│   └── dashboards/                       # Executive Lightning Dashboard
├── data/                                 # Demonstration Data & Seeder
│   ├── students.csv                      # 10 Student records
│   ├── companies.csv                     # 4 Recruiting Companies
│   ├── jobs.csv                          # 5 Job Openings
│   ├── applications.csv                  # 15 Applications
│   ├── interviews.csv                    # 5 Interview evaluations
│   └── insert_sample_data.apex           # Automated Apex data seeder
├── scripts/
│   ├── test_automations.apex             # Anonymous Apex functional checks
│   ├── salesforce_data_loader.py         # Optional REST API sample data loader
│   └── generate_*.py                     # Metadata and sample-data generators
├── docs/                                 # Academic Project Documentation
│   ├── CareerConnect_Project_Report.md   # Complete 17-Section Project Report
│   ├── Salesforce_Setup_Guide.md         # Step-by-step Setup & Deployment Guide
│   ├── Data_Model_ERD.md                 # Schema Dictionary & Formulas
│   ├── Testing_and_Validation_Report.md  # Formal QA Matrix & Results
│   └── Resume_and_Interview_Prep.md      # Resume Bullets & Viva Guide
└── README.md
```

---

## 5. Run the Project

CareerConnect is a Salesforce DX project, not a local web application. Its objects,
flows, app, reports, and dashboards run in a Salesforce org. The Python scripts are
optional tooling; Salesforce CLI deployment does not require Python or the packages
in `requirements.txt`.

### Prerequisites

- A Salesforce Developer Edition org, Trailhead Playground, or sandbox.
- Salesforce CLI (`sf`) installed and available in your terminal.
- Permission to deploy metadata and assign permission sets in that org.

### Deploy and open CareerConnect

Run these commands from the project root:

```bash
# Log in to your development or sandbox org
sf org login web --alias CareerConnectOrg --set-default

# Deploy the metadata in force-app/
sf project deploy start --target-org CareerConnectOrg

# Grant your user access to the app's custom objects and fields
sf org assign permset --name CareerConnect_Administrator --target-org CareerConnectOrg
```

After deployment, log in to that org, open the App Launcher, and select **CareerConnect**.
You can create records manually or load the demonstration data below.

### Optional: load demonstration data

> **Warning:** `data/insert_sample_data.apex` deletes up to 100 existing records from
> each CareerConnect custom object before inserting the sample records. Use it only
> in a disposable development org or after confirming that the org contains no data
> you need to keep. Do not run it in production.

```bash
sf apex run -f data/insert_sample_data.apex --target-org CareerConnectOrg
```

### Verify the setup

This is an anonymous Apex functional-check script, not a Salesforce Apex unit-test
class. Run it in a development org; it creates and then deletes its own temporary
records. Check the command output and debug logs for assertion failures.

```bash
sf apex run -f scripts/test_automations.apex --target-org CareerConnectOrg
```

For manual setup, see [docs/Salesforce_Setup_Guide.md](docs/Salesforce_Setup_Guide.md).

### Optional Python data loader

To load CSV data through the Salesforce REST API instead, install the optional Python
dependencies with `python -m pip install -r requirements.txt`, configure
`SF_USERNAME`, `SF_PASSWORD`, `SF_SECURITY_TOKEN`, and optionally `SF_DOMAIN` in a
local `.env` file, then run `python scripts/salesforce_data_loader.py`. This loader
creates companies, jobs, and students; the Apex seeder above also creates
applications and interviews. Never commit `.env` credentials.

---

## 6. Automations & Scoring Logic

### Flow 1: Application Status Automation
- **Trigger**: `Application__c` record is updated.
- **Condition**: `Application_Status__c = 'Selected'`.
- **Action**: Queries related `Student__c` and updates `Placement_Status__c` to **`Placed`**.

### Flow 2: New Application Notification
- **Trigger**: `Application__c` record is created.
- **Action**: Dispatches instant recruitment notifications via contextual Chatter posts and notification queues without hardcoding personal email addresses.

### Flow 3: Job Eligibility Tracking
- **Trigger**: `Application__c` record is created.
- **Action**: Compares applicant's `CGPA__c` against job's `Minimum_CGPA__c`. Automatically transitions eligible students to `In Progress` and rejects ineligible applications.

### Employability Score Formula
$$\text{Score (0-100)} = \underbrace{\left(\frac{\min(10, \text{CGPA})}{10} \times 40\right)}_{\text{Academics: Max 40}} + \underbrace{\text{Internships}}_{\text{Max 20}} + \underbrace{\min(20, \text{Certs} \times 10)}_{\text{Certifications: Max 20}} + \underbrace{\min(20, \text{Projects} \times 5)}_{\text{Projects: Max 20}}$$

Protected by defensive `BLANKVALUE` handling to ensure zero errors on incomplete profiles.

---

## 7. Sample Demonstration Data

| Object | Count | Sample Names / Codes |
| :--- | :---: | :--- |
| **Companies** | 4 | CloudTech Solutions, DataNova Analytics, ApexGlobal Consulting, CyberNexus Systems |
| **Jobs** | 5 | Associate Cloud Engineer, Junior Data Analyst, Salesforce Developer Trainee, Frontend Engineer, Information Security Analyst |
| **Students** | 10 | Aarav Sharma (CSE), Ananya Iyer (IT), Rohan Patel (CSE), Sneha Reddy (ECE), Vikram Malhotra (CSE), Priya Nair (IT), Aditya Verma (Mech), Ishita Mukherjee (ECE), Karan Singhania (CSE), Meera Joshi (IT) |
| **Applications** | 15 | Covering Selected (3), Interviewing (5), Shortlisted (2), Applied (3), Rejected (2) |
| **Interviews** | 5 | Rounds 1 to 4 with evaluator scores, results (`Passed`, `Scheduled`), and feedback |

---

## 8. Verification & Test Results

The included anonymous Apex functional-check script can be run with the CLI command
above or pasted into **Developer Console -> Debug -> Open Execute Anonymous Window**.
It checks student scoring, record creation, and application eligibility, then creates
and deletes temporary records. It also updates an application to `Selected` and logs
the student's placement status; that placement status is not currently asserted by
the script. Review the debug output for assertion failures.

For complete quality assurance details, see [docs/Testing_and_Validation_Report.md](docs/Testing_and_Validation_Report.md).

---

## 9. Academic Project Links & Resources

- [Comprehensive Project Report (17 Sections)](docs/CareerConnect_Project_Report.md)
- [Salesforce Setup & Deployment Guide](docs/Salesforce_Setup_Guide.md)
- [Data Model & Schema Dictionary](docs/Data_Model_ERD.md)
- [Testing & Validation Report](docs/Testing_and_Validation_Report.md)
- [Resume Description & Interview Prep](docs/Resume_and_Interview_Prep.md)
