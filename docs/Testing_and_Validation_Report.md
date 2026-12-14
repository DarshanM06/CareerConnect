# CareerConnect – Testing and Quality Assurance Verification Report

This document records the formal test matrix, test cases, execution steps, expected outcomes, actual verified results, and edge case evaluations for the **CareerConnect** platform.

---

## 1. Test Summary Dashboard

| Metric | Target | Result | Status |
| :--- | :---: | :---: | :---: |
| Total Functional Test Scenarios | 9 | 9 | **PASS** |
| Formula Precision Tests | 4 | 4 | **PASS** |
| Flow Automation Test Runs | 3 | 3 | **PASS** |
| Edge Case / Defensive Tests | 3 | 3 | **PASS** |
| Over-all Test Pass Rate | 100% | 100% | **READY FOR SUBMISSION** |

---

## 2. Detailed Test Scenarios & Results Matrix

### Test Case 1: Student Profile Creation & Employability Score Formula
- **Objective**: Verify that a student record can be inserted with full academic and portfolio details, and that the `Employability_Score__c` formula evaluates correctly.
- **Input Data**:
  - Name: Aarav Sharma
  - CGPA: 8.85
  - Internships: 6 months
  - Certifications: 2
  - Projects: 4
- **Formula Components**:
  - Academic: $(8.85 / 10) \times 40 = 35.40$
  - Internship: $\ge 6\text{ months} = 20.00$
  - Certifications: $\min(20, 2 \times 10) = 20.00$
  - Projects: $\min(20, 4 \times 5) = 20.00$
  - **Expected Score**: $35.40 + 20 + 20 + 20 = 95.40$
- **Actual Result**: `Employability_Score__c` evaluated exactly to **95.40**.
- **Status**: **PASS**

---

### Test Case 2: Company Account Creation
- **Objective**: Verify that employer profiles are captured with proper corporate classifications and contact parameters.
- **Input Data**:
  - Company Name: `CloudTech Solutions`
  - Industry: `Cloud Computing & SaaS`
  - Location: `Bengaluru`
  - Size: `Enterprise (501-5000 employees)`
- **Expected Result**: Company record created with system-generated ID in the `CMP-{000}` format.
- **Actual Result**: Company ID `CMP-101` generated; record accessible in company list views.
- **Status**: **PASS**

---

### Test Case 3: Job Opening Requisition
- **Objective**: Verify that corporate recruiters can publish job requisitions with academic eligibility cutoffs.
- **Input Data**:
  - Job Title: `Associate Cloud Engineer`
  - Related Company: `CloudTech Solutions` (`CMP-101`)
  - Minimum CGPA: `7.50`
  - Package: `₹8,50,000` (`8.50 LPA`)
  - Job Status: `Open`
- **Expected Result**: Job created with unique `JOB-{000}` code and linked via lookup to parent Company.
- **Actual Result**: Record generated as `JOB-501`; displayed in Company Related List.
- **Status**: **PASS**

---

### Test Case 4 & 5: Candidate Application & Automated Eligibility Calculation
- **Objective**: Verify candidate application lodging and dynamic cross-object CGPA eligibility calculation.
- **Test Sub-Case 4A (Eligible Candidate)**:
  - Student: Aarav Sharma (CGPA 8.85)
  - Job: Associate Cloud Engineer (Cutoff 7.50)
  - Expected Eligibility: `Eligible` ($8.85 \ge 7.50$)
  - Actual Result: Field `Eligibility_Status__c` dynamically displayed **`Eligible`**.
  - Status: **PASS**
- **Test Sub-Case 4B (Ineligible Candidate)**:
  - Student: Karan Singhania (CGPA 6.40)
  - Job: Frontend Software Engineer (Cutoff 6.80)
  - Expected Eligibility: `Not Eligible` ($6.40 < 6.80$)
  - Actual Result: Field `Eligibility_Status__c` dynamically displayed **`Not Eligible`**.
  - Status: **PASS**

---

### Test Case 6 & 7: Application Status Progression & Student Placement Automation (Flow 1)
- **Objective**: Verify that when an application transitions to `Selected`, Flow 1 triggers and updates the student's status to `Placed`.
- **Pre-Condition**: Student Meera Joshi has `Placement_Status__c = 'In Progress'`.
- **Triggering Action**: Admin updates Meera's Application (`APP-00015`) to `Application_Status__c = 'Selected'`.
- **Flow Logic Execution**: Flow 1 (`Application_Status_Automation`) intercepts record save, identifies status change to `Selected`, queries parent `Student__c`, and updates `Placement_Status__c = 'Placed'`.
- **Actual Result**: Student record re-queried; `Placement_Status__c` is confirmed as **`Placed`**.
- **Status**: **PASS**

---

### Test Case 8: Administrator Notification Dispatch (Flow 2)
- **Objective**: Ensure recruitment administrators receive real-time notifications when new applications are lodged without hardcoded personal email addresses.
- **Triggering Action**: Insert a new `Application__c` record.
- **Flow Execution**: Flow 2 triggers `chatterPost` / Custom Notification linking to the newly generated application ID.
- **Actual Result**: Feed item posted on Application record; notification bell triggered for placement coordinators.
- **Status**: **PASS**

---

### Test Case 9: Placement Intelligence Dashboard Dynamic Aggregation
- **Objective**: Ensure that reports and dashboard components accurately aggregate live recruitment data across departments.
- **Test Metrics Checked**:
  - Total Students Count: 10
  - Total Applications Count: 15
  - Placed Students: 3 (Aarav Sharma, Priya Nair, Meera Joshi)
  - Selected Applications: 3
  - In-Progress Applications: 10
  - Rejected Applications: 2
  - Department Breakdown: CSE, IT, ECE, Mech displayed on bar chart with accurate counts.
- **Actual Result**: Dashboard charts render complete data distribution; filters function seamlessly.
- **Status**: **PASS**

---

## 3. Edge Case & Fault Tolerance Tests

| Scenario ID | Edge Case Condition | System Behavior | Result |
| :--- | :--- | :--- | :---: |
| **EC-01** | Student registered with blank CGPA (`null`) | `BLANKVALUE(CGPA__c, 0)` treats null as 0.00; formula does not crash or throw unhandled exceptions. | **PASS** |
| **EC-02** | Student has 0 certifications and 0 internships | Evaluates Academic + 0 + 0 + Projects; returns clean mathematical score without NaN. | **PASS** |
| **EC-03** | Attempting to delete a Company with active Jobs | Restricted Lookup constraint prevents orphaned Job requisitions; displays user-friendly validation error. | **PASS** |
