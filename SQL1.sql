-- create database if not exists sql_assessment;
use SQL_assessment;

-- create table Products (
--     ProductID int primary key,
--     ProductName varchar(100) not null,
--     Category varchar(50) not null,
--     Price decimal(10, 2) not null,
--     Stock int not null,
--     Rating decimal(3, 1),
--     Discount decimal(5, 2)
-- );

-- insert into Products (ProductID, ProductName, Category, Price, Stock, Rating, Discount) VALUES
-- (101, 'Samsung Phone', 'Electronics', 25000, 15, 4.5, 10),
-- (102, 'Nike Shoes', 'Fashion', 3500, 25, 4.2, 15),
-- (103, 'Apple iPhone', 'Electronics', 75000, 8, 4.8, NULL),
-- (104, 'Puma T-Shirt', 'Fashion', 1200, 40, 3.9, 20),
-- (105, 'Dell Laptop', 'Electronics', 55000, 5, 4.6, 5),
-- (106, 'Wooden Chair', 'Furniture', 4500, 12, 4.1, NULL),
-- (107, 'Samsung TV', 'Electronics', 42000, 0, 4.3, 12),
-- (108, 'Office Table', 'Furniture', 8500, 10, 4.0, 8),
-- (109, 'Adidas Shoes', 'Fashion', 5000, 18, 4.7, 10),
-- (110, 'HP Laptop', 'Electronics', 48000, 7, 4.4, NULL);

select productname,price,rating from Products
where category in ('electronics','fashion') and
(price between 3000 and 60000) and (Rating>4.2) and(Stock>0)
order by Rating desc;

-- select ProductName from Products
-- where stock>0 and category !='furniture'
-- order by Price desc limit 3;

-- select 
-- min(price) as minimumprice,
-- max(price) as maximumprice,
-- avg(price) as averageprice,
-- sum(stock) as totalstock from products where category='Electronics'
-- and discount is not null;

-- select ProductName from products
-- where (productname like 'S%'or
-- productname like "%laptop")
-- and stock!=0;

-- SET SQL_SAFE_UPDATES = 0;
-- update products
-- set price=price+(0.10*price)
-- where category='Electronics' and (rating>4.4)  and (discount is null or discount<10);


-- delete from products where stock=0 or (rating <4.0 and price<1500);
-- SET SQL_SAFE_UPDATES = 1;
