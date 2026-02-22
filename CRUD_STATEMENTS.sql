-- CRUD Operations for EduTrack

-- 1. CREATE: Add a new student
INSERT INTO students_student (name, email, register_number, course, batch, department, status, created_at)
VALUES ('Rahul Nair', 'rahul@example.com', 'REG2024001', 'B.Tech CS', '2024-28', 'Computer Science', 'Active', NOW());

-- 2. READ: Get all students
SELECT * FROM students_student;

-- 3. UPDATE: Change student status
UPDATE students_student SET status = 'Inactive' WHERE register_number = 'REG2024001';

-- 4. DELETE: Remove a student
DELETE FROM students_student WHERE id = 1;

-- 5. FILTER: Find students by department
SELECT * FROM students_student WHERE department = 'Computer Science';

-- 6. AGGREGATE: Count students per department
SELECT department, COUNT(*) as student_count 
FROM students_student 
GROUP BY department;

-- 7. AGGREGATE: Get total approved achievements
SELECT COUNT(*) FROM students_achievement WHERE status = 'Approved';
