USE EmployeeDB;

SELECT e.name AS employee, m.name AS manager
FROM Employee e LEFT JOIN Employee m
ON e.manager_id = m.eid ORDER BY e.eid;

SELECT COUNT(*) AS combinations
FROM Employee CROSS JOIN Department;


DELIMITER //
CREATE PROCEDURE GetEmployeeCount(OUT p_count INT)
BEGIN
 SELECT COUNT(*) INTO p_count FROM Employee;
END //
DELIMITER ;
CALL GetEmployeeCount(@total);
SELECT @total;

SELECT * FROM employee;

start transaction;
