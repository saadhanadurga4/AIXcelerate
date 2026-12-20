use sql_assessment;

CREATE TABLE FoodOrders (
    OrderID int primary key,
    CustomerName varchar(50) not null,
    Restaurant varchar(50) not null,
    Amount decimal(10, 2) not null,
    DeliveryFee decimal(10, 2) not null,
    Status varchar(20) not null,
    Rating decimal(2, 1) null
);

insert into FoodOrders (OrderID, CustomerName, Restaurant, Amount, DeliveryFee, Status, Rating) VALUES
(301, 'Arun', 'Pizza Hub', 850, 40, 'Delivered', 4.5),
(302, 'Priya', 'Burger King', 450, 30, 'Delivered', 4.2),
(303, 'Kavin', 'Spice Kitchen', 1200, 50, 'Cancelled', null),
(304, 'Divya', 'Pizza Hub', 950, 40, 'Delivered', 4.8),
(305, 'Ravi', 'Royal Biryani', 650, 35, 'Pending', null),
(306, 'Meena', 'Burger King', 300, 25, 'Delivered', 3.8),
(307, 'Suresh', 'Spice Kitchen', 1500, 60, 'Delivered', 4.9),
(308, 'Kavya', 'Royal Biryani', 750, 35, 'Cancelled', null),
(309, 'Rajesh', 'Pizza Hub', 1800, 70, 'Delivered', 4.7),
(310, 'Anitha', 'Spice Kitchen', 550, 30, 'Pending', null);

select * from FoodOrders
where amount between 500 and 1500
and status='delivered' and rating>=4.5 and restaurant!='burger king';


select customerName,restaurant, 
amount+deliveryFee as total_payable
from foodOrders where status='delivered'
order by total_payable desc limit 3;

select sum(amount+deliveryFee) as totalrevenue,
avg(amount) as averageorderamount,
max(amount) as maximumorderamount,
count(*) as deliveredorders from foodOrders where status='delivered' and restaurant in('pizza hub','spice kitchen');


select * from foodOrders
where (restaurant like 'P%' or
restaurant like '%Kitchen')
and rating is not null 
and deliveryfee>30
order by rating desc ,amount asc;

SET SQL_SAFE_UPDATES = 0;
update foodorders
set deliveryfee=0 
where status='delivered' and amount>1000 and rating>4.5;


delete from foodorders 
where status='cancelled' and rating is null and amount<1000;
SET SQL_SAFE_UPDATES=1;

