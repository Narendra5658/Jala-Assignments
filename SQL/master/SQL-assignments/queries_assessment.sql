USE SqlAssignment;
GO

-- 1. Display salesperson details
SELECT Snum, Sname, City, Comm
FROM SalesPeople;
GO


-- 2. Display unique salesperson numbers from Orders
SELECT DISTINCT Snum
FROM Orders;
GO


-- 3. Salespeople in London with their commission
SELECT Sname, Comm
FROM SalesPeople
WHERE City = 'London';
GO


-- 4. Customers with rating = 100
SELECT Cname
FROM Customers
WHERE Rating = 100;
GO


-- 5. Order details
SELECT Onum, Amt, Odate
FROM Orders;
GO


-- 6. Customers in San Jose with rating > 200
SELECT Cname, City, Rating
FROM Customers
WHERE City = 'San Jose' AND Rating > 200;
GO


-- 7. Customers in San Jose OR rating > 200
SELECT Cname, City, Rating
FROM Customers
WHERE City = 'San Jose' OR Rating > 200;
GO


-- 8. Orders greater than 1000
SELECT *
FROM Orders
WHERE Amt > 1000;
GO


-- 9. Salespeople in London with commission > 0.10
SELECT Sname, City, Comm
FROM SalesPeople
WHERE City = 'London' AND Comm > 0.10;
GO


-- 10. Customers excluding rating <=100 unless in Rome (fixed logic)
SELECT Cname, City, Rating
FROM Customers
WHERE Rating > 100 OR City = 'Rome';
GO


-- 11. Salespeople in Barcelona or London
SELECT Sname, City
FROM SalesPeople
WHERE City IN ('Barcelona', 'London');
GO


-- 12. Commission between 0.10 and 0.12 (exclusive)
SELECT Sname, Comm
FROM SalesPeople
WHERE Comm > 0.10 AND Comm < 0.12;
GO


-- 13. Customers with NULL city
SELECT Cname
FROM Customers
WHERE City IS NULL;
GO


-- 14. Orders on specific dates
SELECT *
FROM Orders
WHERE Odate IN ('1994-10-03', '1994-10-04');
GO


-- 15. Customers serviced by Peel or Motika
SELECT C.Cname
FROM Customers C
JOIN SalesPeople S ON C.Snum = S.Snum
WHERE S.Sname IN ('Peel', 'Motika');
GO


-- 16. Customers whose names start with A or B
SELECT Cname
FROM Customers
WHERE Cname LIKE 'A%' OR Cname LIKE 'B%';
GO


-- 17. Orders with valid amount (fixed condition)
SELECT *
FROM Orders
WHERE Amt IS NOT NULL AND Amt != 0;
GO


-- 18. Count of salespeople with orders
SELECT COUNT(DISTINCT Snum) AS TotalSalespeople
FROM Orders;
GO


-- 19. Largest order per salesperson per date
SELECT Snum, Odate, MAX(Amt) AS LargestOrder
FROM Orders
GROUP BY Snum, Odate
ORDER BY Odate;
GO


-- 20. Largest orders > 3000
SELECT Snum, Odate, MAX(Amt) AS LargestOrder
FROM Orders
WHERE Amt > 3000
GROUP BY Snum, Odate;
GO


-- 21. Day with highest total order amount (fixed)
SELECT Odate, SUM(Amt) AS TotalAmount
FROM Orders
GROUP BY Odate
ORDER BY TotalAmount DESC;
GO


-- 22. Count orders on Oct 3
SELECT COUNT(*) AS OrdersCount
FROM Orders
WHERE Odate = '1994-10-03';
GO


-- 23. Count distinct cities
SELECT COUNT(DISTINCT City)
FROM Customers;
GO


-- 24. Smallest order per customer
SELECT Cnum, MIN(Amt) AS SmallestOrder
FROM Orders
GROUP BY Cnum;
GO


-- 25. First customer name starting with G
SELECT TOP 1 Cname
FROM Customers
WHERE Cname LIKE 'G%'
ORDER BY Cname;
GO


-- 27. Commission (12%) on each order
SELECT Onum, Snum, Amt, Amt * 0.12 AS Commission
FROM Orders;
GO


-- 29. Total orders per day (descending)
SELECT Odate, COUNT(*) AS TotalOrders
FROM Orders
GROUP BY Odate
ORDER BY TotalOrders DESC;
GO


-- 30. Salespeople and customers in same city
SELECT S.Sname, C.Cname, S.City
FROM SalesPeople S
JOIN Customers C ON S.City = C.City;
GO


-- 31. Customers with their salesperson
SELECT C.Cname, S.Sname
FROM Customers C
JOIN SalesPeople S ON C.Snum = S.Snum;
GO


-- 32. Order number with customer name
SELECT O.Onum, C.Cname
FROM Orders O
JOIN Customers C ON O.Cnum = C.Cnum;
GO


-- 33. Order with customer & salesperson
SELECT O.Onum, S.Sname, C.Cname
FROM Orders O
JOIN Customers C ON O.Cnum = C.Cnum
JOIN SalesPeople S ON O.Snum = S.Snum;
GO


-- 34. Customers serviced by salespeople with commission > 0.12
SELECT C.Cname, S.Sname
FROM Customers C
JOIN SalesPeople S ON C.Snum = S.Snum
WHERE S.Comm > 0.12;
GO


-- 35. Commission on orders where rating > 100
SELECT S.Sname, O.Amt * S.Comm AS Commission, C.Rating
FROM Orders O
JOIN Customers C ON O.Cnum = C.Cnum
JOIN SalesPeople S ON O.Snum = S.Snum
WHERE C.Rating > 100;
GO