# Database Schema - CampusPulse (SQL)

## 1. Student Table (`students_student`)
| Field | Type | Constraints |
|-------|------|-------------|
| id | INT | Primary Key, Auto Increment |
| name | VARCHAR(100) | Not Null |
| email | VARCHAR(254) | Not Null |
| register_number | VARCHAR(20) | Unique, Not Null |
| course | VARCHAR(100) | Not Null |
| batch | VARCHAR(50) | Not Null |
| department | VARCHAR(100) | Not Null |
| status | VARCHAR(10) | Choices: Active, Inactive |
| created_at | DATETIME | Auto-now |

## 2. Category Table (`students_category`)
| Field | Type | Constraints |
|-------|------|-------------|
| id | INT | Primary Key, Auto Increment |
| name | VARCHAR(100) | Not Null |
| description | TEXT | |
| created_at | DATETIME | Auto-now |

## 3. Achievement Table (`students_achievement`)
| Field | Type | Constraints |
|-------|------|-------------|
| id | INT | Primary Key, Auto Increment |
| student_id | INT | Foreign Key (Student) |
| category_id | INT | Foreign Key (Category) |
| title | VARCHAR(200) | Not Null |
| description | TEXT | |
| proof | VARCHAR(100) | Image Path |
| date | DATE | Not Null |
| status | VARCHAR(10) | Choices: Pending, Approved, Rejected |
| created_at | DATETIME | Auto-now |
