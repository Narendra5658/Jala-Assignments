--1.Customers in San Jose with rating > 200
SELECT Cname, City, Rating
FROM Customers
WHERE City = 'San Jose' AND Rating > 200;
GO


--2.customers in San Jose OR rating > 20
SELECT Cname, City, Rating
FROM Customers
WHERE City = 'San Jose' OR Rating > 200;
GO


--3.Orders greater than 1000
SELECT *
FROM Orders
WHERE Amt > 1000;
GO


--4.Salespeople in London with commission > 0.10
SELECT Sname, City, Comm
FROM SalesPeople
WHERE City = 'London' AND Comm > 0.10;
GO