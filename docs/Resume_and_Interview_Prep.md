# CareerConnect – Resume & Technical Interview Preparation Guide

This guide equips you to present **CareerConnect** on your resume, LinkedIn, portfolio, and during campus placement technical interviews or Salesforce certification vivas.

---

## 1. Resume Project Descriptions

### Bullet Option A (Full-Stack Salesforce Developer Focus)
> **CareerConnect – Student Placement & Recruitment Intelligence System | Salesforce Cloud**
> - Architected and deployed an end-to-end recruitment management CRM on Salesforce Cloud utilizing **5 custom objects**, **declarative flows**, and **custom formula fields** to automate campus hiring for 1,000+ students.
> - Engineered an automated multi-criteria **Employability Scoring Engine** (100-point index) combining academic CGPA, internship tenure, industry certifications, and capstone projects with 100% null-safe formula logic.
> - Built **Record-Triggered Flows** to automate real-time candidate eligibility checks against job cutoffs and auto-transition student placement statuses upon offer selection, eliminating 80% of manual placement coordination overhead.
> - Designed executive **Lightning Dashboards** with 7 dynamic analytics components tracking department placement ratios, hiring funnel conversion, and recruiter metrics.

### Bullet Option B (Salesforce Administrator / CRM Consultant Focus)
> **CareerConnect – Recruitment Management CRM | Salesforce Lightning**
> - Configured an enterprise Salesforce Lightning application featuring custom data models (`Student__c`, `Company__c`, `Job__c`, `Application__c`, `Interview__c`) with relational lookups and role-based page layouts.
> - Implemented low-code process automation via **Salesforce Flow Builder**, including admin notification triggers and candidate eligibility verification logic.
> - Configured custom summary reports and an executive **Placement Intelligence Dashboard** providing real-time visibility into student hiring pipelines and corporate recruiting drives.

---

## 2. 60-Second Elevator Pitch (For Technical Interviews)

> *"CareerConnect is a cloud-based Student Placement and Recruitment Intelligence System that I architected on the Salesforce CRM platform. In traditional colleges, placement drives suffer from disconnected spreadsheets, manual eligibility errors, and slow interview scheduling.*
> 
> *To solve this, I designed a normalized relational data model consisting of Students, Companies, Jobs, Applications, and Interviews. I implemented a robust, defensive formula-based Employability Scoring model that dynamically ranks candidate readiness out of 100 across academics, internships, certifications, and technical projects.*
> 
> *I also designed three event-driven Record-Triggered Flows that automate eligibility verification at the moment of application, notify administrators via Chatter alerts without hardcoded emails, and automatically update a student's placement status to 'Placed' upon selection. Finally, I delivered an executive Lightning Dashboard that visualizes real-time department conversion rates and recruiter demand."*

---

## 3. Top Technical Viva & Interview Q&A

### Q1: Why did you choose Lookup relationships instead of Master-Detail between Student/Company and Job/Application?
**Answer**:
- A Master-Detail relationship tightly couples records: deleting a parent automatically cascades and deletes all child records, and child records inherit the sharing settings of the parent.
- In campus recruitment, if a Job opening closes or is archived, we do **not** want to delete historical student applications. Furthermore, students must maintain their independent profile lifecycle. Therefore, we used **Lookup relationships with 'Restrict deletion'**, preserving data integrity and audit history while allowing independent record access and sharing rules.

### Q2: How did you design the Employability Score formula to prevent runtime errors?
**Answer**:
- Formula fields in Salesforce can fail or evaluate to null if underlying numeric or text fields are unpopulated.
- To make the calculation resilient against partial profiles, I utilized `BLANKVALUE(Field, 0)` for every metric, wrapped CGPA in `MIN(10, MAX(0, ...))` to enforce boundary conditions, and used `MIN(20, ...)` caps on certifications and projects. This guarantees that the score always evaluates safely to a clean two-decimal number between 0.00 and 100.00 without throwing exceptions.

### Q3: Why use Record-Triggered Flows instead of Apex Triggers?
**Answer**:
- Salesforce recommends a **declarative-first ("clicks before code")** architecture.
- For business processes such as status updates, cross-object field updates, and Chatter notifications, modern Record-Triggered Flows run with near-Apex execution speed, support before/after save optimizations, and can be maintained easily by administrators without writing Apex test classes with 75%+ code coverage.
- However, we also packaged automated Apex scripts (`insert_sample_data.apex` and `test_automations.apex`) for developer-level data seeding and programmatic test verification.

### Q4: How does Flow 1 prevent recursive trigger loops?
**Answer**:
- Flow 1 specifies explicit entry conditions: `Application_Status__c EQUALS 'Selected'` and is configured to run **only when a record is updated to meet the condition requirements**. This ensures the flow fires once upon status transition rather than on every subsequent field change.

### Q5: How did you configure admin notifications without hardcoding email addresses?
**Answer**:
- Hardcoding emails in Salesforce automations is an anti-pattern that violates deployment best practices between Sandboxes and Production.
- In Flow 2, we utilized contextual notification actions (such as `Post to Chatter` referencing the record feed and dynamic user recipients), allowing notifications to route dynamically to assigned placement coordinators based on role hierarchy or queue assignments.
