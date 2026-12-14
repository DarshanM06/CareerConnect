# CareerConnect – Data Model & Entity-Relationship Documentation

## 1. Entity-Relationship Overview

The CareerConnect data model is designed around five core custom objects linked through strategic lookup relationships that represent the end-to-end higher education campus recruitment lifecycle.

```mermaid
erDiagram
    STUDENT ||--o{ APPLICATION : "submits (1:N)"
    COMPANY ||--o{ JOB : "offers (1:N)"
    JOB ||--o{ APPLICATION : "receives (1:N)"
    APPLICATION ||--o{ INTERVIEW : "has rounds (1:N)"

    STUDENT {
        Id Id PK
        String Name "Student Full Name"
        AutoNumber Student_ID__c "STU-{0000}"
        Email Email__c "Unique Student Email"
        Picklist Department__c "CSE, IT, ECE, Mech, EEE, Civil"
        Number CGPA__c "0.00 to 10.00"
        LongText Skills__c "Key Technical Proficiencies"
        Number Graduation_Year__c "YYYY"
        LongText Certifications__c "Details of Credentials"
        Number Certifications_Count__c "Count of Certifications"
        Picklist Internship_Experience__c "Yes / No"
        Number Internship_Experience_Months__c "Duration in Months"
        Number Projects_Completed__c "Count of Capstone Projects"
        Formula Employability_Score__c "Score out of 100"
        Picklist Placement_Status__c "Not Applied, In Progress, Placed, Opted Out"
    }

    COMPANY {
        Id Id PK
        String Name "Company Name"
        AutoNumber Company_ID__c "CMP-{000}"
        Picklist Industry__c "IT, SaaS, FinTech, Consulting, etc."
        String Location__c "Headquarters or Office City"
        Url Website__c "Corporate URL"
        Picklist Company_Size__c "Startup, Mid-Size, Enterprise, MNC"
        Email Contact_Email__c "Recruitment Point of Contact"
        String HR_Contact_Name__c "Lead Campus HR"
    }

    JOB {
        Id Id PK
        String Name "Job Title"
        AutoNumber Job_Code__c "JOB-{000}"
        Lookup Company__c "FK to Company__c"
        Number Minimum_CGPA__c "Academic Cutoff (e.g. 7.50)"
        LongText Required_Skills__c "Required Skill Stack"
        Currency Package__c "Annual CTC (INR)"
        Number Package_LPA__c "CTC in Lakhs Per Annum"
        String Job_Location__c "Base Work Location"
        Picklist Job_Status__c "Open, In Progress, Closed, Draft"
        Number Openings_Count__c "Available Vacancies"
    }

    APPLICATION {
        Id Id PK
        AutoNumber Name "APP-{00000} (PK)"
        Lookup Student__c "FK to Student__c"
        Lookup Job__c "FK to Job__c"
        Date Application_Date__c "Submission Date"
        Picklist Application_Status__c "Applied, Shortlisted, Interviewing, Selected, Rejected, Withdrawn"
        Formula Eligibility_Status__c "Eligible / Not Eligible"
    }

    INTERVIEW {
        Id Id PK
        AutoNumber Name "INT-{00000} (PK)"
        Lookup Application__c "FK to Application__c"
        DateTime Interview_Date__c "Interview Schedule"
        Picklist Interview_Round__c "Round 1, Round 2, Round 3, Round 4"
        Picklist Result__c "Scheduled, Passed, Failed, On Hold"
        LongText Feedback__c "Evaluator Observations"
        String Interviewer_Name__c "Evaluator Name"
    }
```

---

## 2. Object & Field Dictionary

### Object 1: `Student__c`
- **Label**: Student
- **Plural Label**: Students
- **Sharing Model**: ReadWrite / Private (Enterprise Security)
- **Standard Name Field**: `Name` (Text, 80) – Student Full Name

| Field API Name | Data Type | Requirement | Description / Logic |
| :--- | :--- | :--- | :--- |
| `Student_ID__c` | AutoNumber | System | Display format: `STU-{0000}`, starts at 1001 |
| `Email__c` | Email | Required, Unique | Official institutional email address |
| `Department__c` | Picklist | Required | CSE, IT, ECE, Mech, EEE, Civil |
| `CGPA__c` | Number(4,2) | Required | Cumulative Grade Point Average (0.00 – 10.00) |
| `Skills__c` | LongTextArea(1000) | Optional | Key technical skills and tools |
| `Graduation_Year__c` | Number(4,0) | Required | Year of degree completion (e.g., 2025) |
| `Certifications__c` | LongTextArea(1000) | Optional | Descriptions of industry certifications |
| `Certifications_Count__c` | Number(2,0) | Optional (Default 0) | Count of verified certifications |
| `Internship_Experience__c` | Picklist | Optional (Default No) | Yes / No binary indicator |
| `Internship_Experience_Months__c` | Number(3,0) | Optional (Default 0) | Total internship experience in months |
| `Projects_Completed__c` | Number(3,0) | Optional (Default 0) | Number of technical capstone projects |
| `Employability_Score__c` | Formula (Number, 2) | Read-Only | Dynamic 100-point composite score |
| `Placement_Status__c` | Picklist | Required (Default 'Not Applied') | Not Applied, In Progress, Placed, Opted Out |

---

### Object 2: `Company__c`
- **Label**: Company
- **Plural Label**: Companies
- **Standard Name Field**: `Name` (Text, 80) – Legal Corporate Name

| Field API Name | Data Type | Requirement | Description / Logic |
| :--- | :--- | :--- | :--- |
| `Company_ID__c` | AutoNumber | System | Display format: `CMP-{000}`, starts at 101 |
| `Industry__c` | Picklist | Required | IT, SaaS, FinTech, Consulting, E-Commerce, etc. |
| `Location__c` | Text(100) | Required | Corporate headquarters city |
| `Website__c` | URL(255) | Optional | Company homepage |
| `Company_Size__c` | Picklist | Optional | Startup, Mid-Size, Enterprise, Global MNC |
| `Contact_Email__c` | Email | Optional | Campus recruiting team email |
| `HR_Contact_Name__c` | Text(80) | Optional | Lead campus recruitment manager |

---

### Object 3: `Job__c`
- **Label**: Job
- **Plural Label**: Jobs
- **Standard Name Field**: `Name` (Text, 100) – Job Title (e.g. Associate Cloud Engineer)

| Field API Name | Data Type | Requirement | Description / Logic |
| :--- | :--- | :--- | :--- |
| `Job_Code__c` | AutoNumber | System | Display format: `JOB-{000}`, starts at 501 |
| `Company__c` | Lookup (`Company__c`) | Required | Recruiting employer (Restrict Delete) |
| `Minimum_CGPA__c` | Number(4,2) | Required | Academic eligibility cutoff (e.g., 7.50) |
| `Required_Skills__c` | LongTextArea(1000) | Optional | Tech stack qualifications |
| `Package__c` | Currency(12,2) | Required | Total Annual Cost to Company (INR) |
| `Package_LPA__c` | Number(4,2) | Optional | Compensation in Lakhs Per Annum |
| `Job_Location__c` | Text(100) | Optional | Primary work location / Remote |
| `Job_Status__c` | Picklist | Required (Default 'Open') | Open, In Progress, Closed, Draft |
| `Openings_Count__c` | Number(4,0) | Optional (Default 1) | Available headcount |

---

### Object 4: `Application__c`
- **Label**: Application
- **Plural Label**: Applications
- **Standard Name Field**: `Name` (AutoNumber: `APP-{00000}`)

| Field API Name | Data Type | Requirement | Description / Logic |
| :--- | :--- | :--- | :--- |
| `Student__c` | Lookup (`Student__c`) | Required | Candidate applicant (Restrict Delete) |
| `Job__c` | Lookup (`Job__c`) | Required | Target job requisition (Restrict Delete) |
| `Application_Date__c` | Date | Required (Default TODAY()) | Submission timestamp |
| `Application_Status__c` | Picklist | Required (Default 'Applied') | Applied, Shortlisted, Interviewing, Selected, Rejected, Withdrawn |
| `Eligibility_Status__c` | Formula (Text) | Read-Only | Evaluates CGPA vs Cutoff |

**Eligibility Status Formula**:
```salesforce
IF(
    ISBLANK(Student__r.CGPA__c) || ISBLANK(Job__r.Minimum_CGPA__c),
    "Pending Verification",
    IF(
        Student__r.CGPA__c >= Job__r.Minimum_CGPA__c,
        "Eligible",
        "Not Eligible"
    )
)
```

---

### Object 5: `Interview__c`
- **Label**: Interview
- **Plural Label**: Interviews
- **Standard Name Field**: `Name` (AutoNumber: `INT-{00000}`)

| Field API Name | Data Type | Requirement | Description / Logic |
| :--- | :--- | :--- | :--- |
| `Application__c` | Lookup (`Application__c`) | Required | Parent candidate application |
| `Interview_Date__c` | DateTime | Required | Date and start time of interview |
| `Interview_Round__c` | Picklist | Required | Round 1 - OA, Round 2 - Tech, Round 3 - System Design, Round 4 - HR |
| `Result__c` | Picklist | Required (Default 'Scheduled') | Scheduled, Passed, Failed, On Hold |
| `Feedback__c` | LongTextArea(2000) | Optional | Evaluator rubric observations |
| `Interviewer_Name__c` | Text(80) | Optional | Name of assessing corporate evaluator |

---

## 3. Employability Score Architecture

The Employability Score is an illustrative composite index designed for campus readiness tracking. It allocates up to 100 points across four balanced dimensions:

$$\text{Employability Score} = S_{\text{Academic}} (40) + S_{\text{Internship}} (20) + S_{\text{Certifications}} (20) + S_{\text{Projects}} (20)$$

### Formula Implementation
```salesforce
(
  /* 1. Academic Performance (Max 40 points) */
  (MIN(10, MAX(0, BLANKVALUE(CGPA__c, 0))) / 10.0) * 40
)
+
(
  /* 2. Internship Experience (Max 20 points) */
  IF(BLANKVALUE(Internship_Experience_Months__c, 0) >= 6, 20,
    IF(BLANKVALUE(Internship_Experience_Months__c, 0) >= 3, 15,
      IF(BLANKVALUE(Internship_Experience_Months__c, 0) >= 1, 10,
        IF(ISPICKVAL(Internship_Experience__c, "Yes"), 10, 0)
      )
    )
  )
)
+
(
  /* 3. Certifications (Max 20 points: 10 pts per certification up to 2) */
  MIN(20, BLANKVALUE(Certifications_Count__c, 0) * 10)
)
+
(
  /* 4. Projects Completed (Max 20 points: 5 pts per project up to 4) */
  MIN(20, BLANKVALUE(Projects_Completed__c, 0) * 5)
)
```

> [!NOTE]
> **Defensive Handling**: By leveraging `BLANKVALUE(Field, 0)`, `MIN()`, and `MAX()`, the formula safely evaluates without throwing null pointer exceptions even when a newly registered student has unpopulated fields.
