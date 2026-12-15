# Write your MySQL query statement below
SELECT email AS Email from Person AS p
GROUP BY email
HAVING COUNT(*)>1