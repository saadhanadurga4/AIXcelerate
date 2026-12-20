use sql_assessment;

create table MovieBookings (
    BookingID int primary key,
    MovieName varchar(50)not null,
    Genre varchar(30)not null,
    Tickets int not null,
    TicketPrice decimal(10, 2)not null,
    PaymentMode varchar(20)not null,
    Status varchar(20)not null,
    Rating decimal(2, 1)null
);

insert into MovieBookings (BookingID, MovieName, Genre, Tickets, TicketPrice, PaymentMode, Status, Rating) VALUES
(401, 'Leo', 'Action', 4, 250, 'UPI', 'Confirmed', 4.5),
(402, 'Jailer', 'Action', 2, 300, 'Card', 'Confirmed', 4.7),
(403, 'Good Night', 'Comedy', 3, 180, 'Cash', 'Cancelled',null),
(404, 'Vikram', 'Action', 5, 280, 'UPI', 'Confirmed', 4.9),
(405, 'Love Today', 'Romance', 2, 200, 'UPI', 'Pending',null),
(406, 'Doctor', 'Comedy', 6, 220, 'Card', 'Confirmed', 4.3),
(407, 'Master', 'Action', 1, 250, 'Cash', 'Confirmed', 4.1),
(408, 'Dada', 'Romance', 4, 190, 'Card', 'Pending',null),
(409, 'Don', 'Comedy', 3, 210, 'UPI', 'Confirmed', 4.2),
(410, 'Kaithi', 'Thriller', 5, 260, 'UPI', 'Confirmed', 4.8);

select * from moviebookings
where status='confirmed' and (genre in ('action','thriller'))
and (tickets between 2 and 5) and(ticketprice>200) and paymentmode !='cash';

select moviename,tickets,ticketprice ,
tickets*ticketprice as total_amount from moviebookings
where status='confirmed'
order by total_amount desc limit 3;

select sum(tickets),
sum(tickets*ticketprice),
avg(ticketprice),
min(ticketprice),
max(ticketprice)
from moviebookings where status='confirmed'
and paymentmode in('UPI','Card');

select * from moviebookings
where (moviename like '%a%' or
moviename like'___' )and
rating is not null and (genre !='Romance')
order by rating desc;
SET SQL_SAFE_UPDATES = 0;
update moviebookings
set ticketprice=ticketprice-(0.20*(ticketprice))
where status='confirmed' and tickets>=4 and paymentmode ='UPI'and rating>4.5;

insert into moviebookings
values(411,'Amaran','Action',3,280,'UPI','pending',NULL);
select * from moviebookings where status='pending'and
tickets*ticketprice>500;
SET SQL_SAFE_UPDATES = 1;