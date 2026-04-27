
-- Create Table
CREATE TABLE employees (
emp_id INT,
name VARCHAR(50),
department VARCHAR(30),
salary INT
);

-- Insert Data
INSERT INTO employees VALUES
(1,'Shivani','IT',50000),
(2,'Aman','HR',40000),
(3,'Riya','IT',60000),
(4,'Raj','Finance',55000);

-- Average Salary by Department
SELECT department, AVG(salary)
FROM employees
GROUP BY department;

-- Highest Salary Employee
SELECT * FROM employees
ORDER BY salary DESC
LIMIT 1;