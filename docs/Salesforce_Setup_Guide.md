# CareerConnect – Complete Salesforce Setup & Deployment Guide

This guide provides step-by-step instructions to configure, deploy, and verify the **CareerConnect** platform in any Salesforce Developer Edition Org, Trailhead Playground, or Sandbox.

---

## Method 1: Automated Deployment Using Salesforce CLI (Recommended)

If you have Salesforce CLI installed on your machine or in VS Code, you can deploy the complete project in under 3 minutes.

### Step 1: Authorize Your Salesforce Org
Open your terminal in the `CareerConnect` directory and log in to your Salesforce Developer Edition or Trailhead Playground:
```bash
sf org login web --alias CareerConnectOrg --set-default
```
A browser window will open. Enter your Salesforce credentials and click **Allow**.

### Step 2: Deploy Source Metadata
Deploy all custom objects, custom fields, tabs, layouts, permission sets, flows, reports, and dashboards to your connected org:
```bash
sf project deploy start --target-org CareerConnectOrg
```
*Alternative legacy command:*
```bash
sfdx force:source:deploy -p force-app
```

### Step 3: Assign the CareerConnect Administrator Permission Set
Grant your admin user full access to the CareerConnect data model:
```bash
sf org assign permset --name CareerConnect_Administrator --target-org CareerConnectOrg
```

### Step 4: Populate Demonstration Sample Data
Execute the included automated Apex seed script:
```bash
sf apex run -f data/insert_sample_data.apex --target-org CareerConnectOrg
```

### Step 5: Run Automated Tests
Execute the automated validation suite:
```bash
sf apex run -f scripts/test_automations.apex --target-org CareerConnectOrg
```

---

## Method 2: Manual Declarative Setup (Salesforce Lightning UI)

If Salesforce CLI is not installed, you can configure CareerConnect using standard point-and-click Salesforce administration.

### Step 1: Create Custom Objects & Fields
Navigate to **Setup (Gear Icon) -> Object Manager -> Create -> Custom Object**.

#### 1. Student (`Student__c`)
- **Label**: `Student` | **Plural Label**: `Students`
- **Record Name**: `Student Full Name` (Data Type: `Text`)
- **Features to Enable**: Allow Reports, Allow Activities, Track Field History.
- **Custom Fields**:
  - `Student_ID__c` (AutoNumber, Format: `STU-{0000}`, Starting Number: `1001`)
  - `Email__c` (Email, Required, Unique)
  - `Department__c` (Picklist: `Computer Science & Engineering`, `Information Technology`, `Electronics & Communication`, `Mechanical Engineering`, `Electrical & Electronics`, `Civil Engineering`)
  - `CGPA__c` (Number: Length 4, Decimal 2, Required)
  - `Skills__c` (Long Text Area: Length 1000, 4 visible lines)
  - `Graduation_Year__c` (Number: Length 4, Decimal 0, Required)
  - `Certifications__c` (Long Text Area: Length 1000)
  - `Certifications_Count__c` (Number: Length 2, Decimal 0, Default 0)
  - `Internship_Experience__c` (Picklist: `No` [Default], `Yes`)
  - `Internship_Experience_Months__c` (Number: Length 3, Decimal 0, Default 0)
  - `Projects_Completed__c` (Number: Length 3, Decimal 0, Default 0)
  - `Placement_Status__c` (Picklist: `Not Applied` [Default], `In Progress`, `Placed`, `Opted Out`)
  - `Employability_Score__c` (Formula, Output: Number, Decimal 2):
    ```salesforce
    (
      (MIN(10, MAX(0, BLANKVALUE(CGPA__c, 0))) / 10.0) * 40
    )
    +
    (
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
      MIN(20, BLANKVALUE(Certifications_Count__c, 0) * 10)
    )
    +
    (
      MIN(20, BLANKVALUE(Projects_Completed__c, 0) * 5)
    )
    ```

#### 2. Company (`Company__c`)
- **Label**: `Company` | **Plural Label**: `Companies`
- **Record Name**: `Company Name` (Data Type: `Text`)
- **Custom Fields**:
  - `Company_ID__c` (AutoNumber, Format: `CMP-{000}`, Starting Number: `101`)
  - `Industry__c` (Picklist: `Information Technology`, `Cloud Computing & SaaS`, `Financial Services & FinTech`, `Management Consulting`, `E-Commerce & Internet`, `Healthcare & Life Sciences`, `Cybersecurity`)
  - `Location__c` (Text: 100, Required)
  - `Website__c` (URL)
  - `Company_Size__c` (Picklist: `Startup (1-50 employees)`, `Mid-Size (51-500 employees)`, `Enterprise (501-5000 employees)`, `Global MNC (5000+ employees)`)
  - `Contact_Email__c` (Email)
  - `HR_Contact_Name__c` (Text: 80)

#### 3. Job (`Job__c`)
- **Label**: `Job` | **Plural Label**: `Jobs`
- **Record Name**: `Job Title` (Data Type: `Text`)
- **Custom Fields**:
  - `Job_Code__c` (AutoNumber, Format: `JOB-{000}`, Starting Number: `501`)
  - `Company__c` (Lookup Relationship to `Company`, Required)
  - `Minimum_CGPA__c` (Number: Length 4, Decimal 2, Required)
  - `Required_Skills__c` (Long Text Area: Length 1000)
  - `Package__c` (Currency: Length 12, Decimal 2, Required)
  - `Package_LPA__c` (Number: Length 4, Decimal 2)
  - `Job_Location__c` (Text: 100)
  - `Job_Status__c` (Picklist: `Open` [Default], `In Progress`, `Closed`, `Draft`)
  - `Openings_Count__c` (Number: Length 4, Decimal 0, Default 1)

#### 4. Application (`Application__c`)
- **Label**: `Application` | **Plural Label**: `Applications`
- **Record Name**: `Application Number` (Data Type: `AutoNumber`, Format: `APP-{00000}`, Starting Number: `1`)
- **Custom Fields**:
  - `Student__c` (Lookup Relationship to `Student`, Required)
  - `Job__c` (Lookup Relationship to `Job`, Required)
  - `Application_Date__c` (Date, Required, Default: `TODAY()`)
  - `Application_Status__c` (Picklist: `Applied` [Default], `Shortlisted`, `Interviewing`, `Selected`, `Rejected`, `Withdrawn`)
  - `Eligibility_Status__c` (Formula, Output: Text):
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

#### 5. Interview (`Interview__c`)
- **Label**: `Interview` | **Plural Label**: `Interviews`
- **Record Name**: `Interview ID` (Data Type: `AutoNumber`, Format: `INT-{00000}`, Starting Number: `1`)
- **Custom Fields**:
  - `Application__c` (Lookup Relationship to `Application`, Required)
  - `Interview_Date__c` (Date/Time, Required)
  - `Interview_Round__c` (Picklist: `Round 1 - Online Assessment`, `Round 2 - Technical Interview`, `Round 3 - System Design & Coding`, `Round 4 - HR & Culture Fit`)
  - `Result__c` (Picklist: `Scheduled` [Default], `Passed`, `Failed`, `On Hold`)
  - `Feedback__c` (Long Text Area: Length 2000)
  - `Interviewer_Name__c` (Text: 80)

---

### Step 2: Create Custom Tabs
Navigate to **Setup -> User Interface -> Tabs -> Custom Object Tabs -> New**.
1. Student -> Tab Style: **People** (`Custom15`)
2. Company -> Tab Style: **Factory** (`Custom32`)
3. Job -> Tab Style: **Lightning** (`Custom83`)
4. Application -> Tab Style: **Form** (`Custom18`)
5. Interview -> Tab Style: **Alarm Clock** (`Custom25`)

---

### Step 3: Create the CareerConnect Lightning Application
1. Navigate to **Setup -> App Manager -> New Lightning App**.
2. **App Details**:
   - App Name: `CareerConnect`
   - Developer Name: `CareerConnect`
   - Description: `Student Placement and Recruitment Intelligence System`
   - Primary Brand Color: `#004B87` (Corporate Blue)
3. **App Options**: Standard Navigation, Desktop & Phone.
4. **Navigation Items**: Add:
   - `Home`
   - `Students`
   - `Companies`
   - `Jobs`
   - `Applications`
   - `Interviews`
   - `Reports`
   - `Dashboards`
5. **User Profiles**: Assign to `System Administrator` and any recruitment coordinator profiles.
6. Click **Save & Finish**.

---

### Step 4: Configure the Salesforce Flows

Navigate to **Setup -> Process Automation -> Flows -> New Flow**.

#### Flow 1: Application Status Automation
- **Type**: Record-Triggered Flow
- **Object**: `Application__c`
- **Trigger**: A record is updated
- **Condition Requirements**: `Application_Status__c` Equals `Selected`
- **When to Run**: Only when a record is updated to meet the condition requirements
- **Optimization**: Actions and Related Records (After Save)
- **Element 1**: **Update Records**
  - Label: `Update Student Placement Status`
  - Select: `Update records related to the application__c record that triggered the flow` -> Record: `Student__r`
  - Set Fields: `Placement_Status__c` <- `Placed`
- Save as `Application_Status_Automation` and click **Activate**.

#### Flow 2: New Application Notification
- **Type**: Record-Triggered Flow
- **Object**: `Application__c`
- **Trigger**: A record is created
- **Optimization**: Actions and Related Records
- **Element 1**: **Action** -> `Post to Chatter`
  - Message: `📢 New Application Received: {!$Record.Name} | Student: {!$Record.Student__r.Name} | Job: {!$Record.Job__r.Name} | Eligibility: {!$Record.Eligibility_Status__c}`
  - Target: `{!$Record.Id}`
- Save as `New_Application_Notification` and click **Activate**.

#### Flow 3: Job Eligibility Tracking
- **Type**: Record-Triggered Flow
- **Object**: `Application__c`
- **Trigger**: A record is created
- **Optimization**: Actions and Related Records
- **Element 1**: **Decision** -> `Evaluate CGPA Cutoff`
  - Rule 1: `Candidate Meets CGPA Criteria`
    - Condition: `{!$Record.Student__r.CGPA__c}` GreaterThanOrEqualTo `{!$Record.Job__r.Minimum_CGPA__c}`
  - Connector: **Update Records** -> Update `Student__c`: Set `Placement_Status__c` = `In Progress` (if currently `Not Applied`).
  - Default Connector: **Update Records** -> Update triggering `Application__c`: Set `Application_Status__c` = `Rejected`.
- Save as `Job_Eligibility_Tracking` and click **Activate**.

---

### Step 5: Insert Sample Data via Developer Console
1. In Salesforce Lightning, click the **Gear Icon -> Developer Console**.
2. Click **Debug -> Open Execute Anonymous Window**.
3. Open the file `data/insert_sample_data.apex`, copy its contents, paste them into the window, and click **Execute**.
4. Check the **Debug Only** log filter to observe the confirmation messages confirming 4 Companies, 5 Jobs, 10 Students, 15 Applications, and 5 Interviews created!

---

### Step 6: Create Reports and Dashboard
1. Navigate to the **Reports** tab -> Click **New Report**.
   - Create Report 1: Report Type `Students` -> Group by `Department__c` and `Placement_Status__c` -> Add average `Employability_Score__c` -> Save as `Student Placement Status Report` in folder `CareerConnect Reports`.
   - Create Report 2: Report Type `Applications` -> Group by `Application_Status__c` -> Save as `Applications by Company and Status`.
   - Create Report 3: Report Type `Students` -> Group by `Department__c` -> Average `Employability_Score__c` -> Save as `Employability Score Analysis`.
2. Navigate to the **Dashboards** tab -> Click **New Dashboard**.
   - Title: `CareerConnect – Placement Intelligence Dashboard`
   - Folder: `CareerConnect Dashboards`
   - Add Metric Component: Total Students (RowCount from Report 1).
   - Add Metric Component: Total Applications (RowCount from Report 2).
   - Add Donut Chart: Applications by Status.
   - Add Grouped Bar Chart: Department-Wise Placement Breakdown.
   - Add Column Chart: Average Employability Score by Department.
   - Click **Save** and **Done**.
