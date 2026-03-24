Commission on orders where rating > 100
SELECT S.Sname, O.Amt * S.Comm AS Commission, C.Rating
FROM Orders O
JOIN Customers C ON O.Cnum = C.Cnum
JOIN SalesPeople S ON O.Snum = S.Snum
WHERE C.Rating > 100;
GO


--customers in san jose with rating greater than 200
SELECT Cname, City, Rating
FROM Customers
WHERE City = 'San Jose' AND Rating > 200;
GO


-- . Customers in San Jose OR rating > 200
SELECT Cname, City, Rating
FROM Customers
WHERE City = 'San Jose' OR Rating > 200;
GO


--  Orders greater than 1000
SELECT *
FROM Orders
WHERE Amt > 1000;
GO
