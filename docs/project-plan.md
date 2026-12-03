# Project Plan

## 1. The Tool

- **Name:** Student Assignment Deadline Tracker
- **Description:** A Python tool that helps students identify overdue assignments and manage their academic deadlines.
- **Category:** Management
- **Track:** A + B (optional input-error handling and regression tests)

## 2. Scope - Input, Processing, and Output

| Component | Description |
|---|---|
| Input | assignments.csv containing name, score, course name, deadline, and completion status. |
| Processing | Filter assignments with an overdue score of at least 1 and summarize the filtered records. |
| Output | Display a formatted terminal table of overdue assignments and summary statistics. |

The score represents the manually calculated number of overdue days. Completed assignments receive a score of 0.

**Definition of Done:** One run command, one input file, and one meaningful output result.

## 3. Open Source Libraries

| Library | Purpose | On the whitelist? |
|---|---|---|
| pandas | Read CSV files and convert data into records. | Yes |
| rich | Display formatted terminal tables. | Yes |
| PyYAML | Read project configuration. | Yes |
| openpyxl | Support Excel output. | Yes |
| loguru | Record program execution logs. | Yes |
| python-dotenv | Load environment variables. | Yes |
| pytest | Run automated tests. | Yes |

## 4. Team and Roles

| Role | GitHub Username |
|---|---|
| Project Manager (PM) | @torjoymorshad |
| Developer | @Islam-sajjadul |
| Documentation | @AminAl69 |
| Reviewer | @hasan6319 |

All members contribute through feature branches, pull requests, and peer reviews.

## 5. Schedule

| Stage | Deliverables |
|---|---|
| Chapter 11 | Repository setup, project plan, task issues, and feature branches. |
| Chapter 12 - Development | Complete input, processing, output, and documentation features. |
| Chapter 12 - Integration | Review and merge individual pull requests into main. |
| Chapter 12 - Testing | Complete manual tests, automated tests, and final documentation. |
| Final Submission | Complete the repository checklist, individual contribution report, and peer evaluation. |

## 6. Risks

| Potential Risk | Mitigation |
|---|---|
| Missing CSV file | Verify the input file path before execution. |
| Incorrect score values | Check that scores are non-negative integers. |
| Outdated overdue scores | Manually update scores before execution. |
| No overdue assignments | Handle empty filtered results without crashing. |
| Git merge conflicts | Review changes carefully and coordinate with team members. |
| Incomplete processing functions | Complete both required functions and run automated tests. |
| Incomplete documentation | Review all required files before submission. |

## 7. Success Criteria

- The program successfully reads the assignment CSV file.
- Overdue assignments are correctly filtered.
- Completed assignments are excluded using a score of 0.
- Results are displayed in a formatted terminal table.
- All three automated tests pass.
- Manual test results are documented accurately.
- Every team member completes a reviewed and merged feature PR.
- All required documentation is completed.
- The final main branch is ready for grading.
