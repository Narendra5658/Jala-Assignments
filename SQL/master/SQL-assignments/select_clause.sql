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
