create database if not exists sql_assessment;
use sql_assessment;
CREATE TABLE Patients (
    PatientID int primary key,
    PatientName varchar(50) not null,
    Age int not null,
    Disease varchar(50)not null,
    BillAmount decimal(10, 2) not null,
    Status varchar(20) not null,
    DischargeDate date null
);
insert into Patients (PatientID, PatientName, Age, Disease, BillAmount, Status, DischargeDate) VALUES
(201, 'Arun', 25, 'Fever', 5000, 'Paid', '2026-12-10'),
(202, 'Priya', 45, 'Diabetes', 25000, 'Pending', NULL),
(203, 'Karthik', 60, 'Heart Disease', 85000, 'Pending', NULL),
(204, 'Divya', 32, 'Fever', 4500, 'Paid', '2026-12-12'),
(205, 'Ravi', 55, 'Diabetes', 35000, 'Paid', '2026-12-14'),
(206, 'Meena', 28, 'Asthma', 12000, 'Pending', NULL),
(207, 'Suresh', 65, 'Heart Disease', 95000, 'Paid', '2026-12-15'),
(208, 'Kavya', 19, 'Fever', 3000, 'Pending', NULL),
(209, 'Rajesh', 48, 'Asthma', 18000, 'Paid', '2026-12-16'),
(210, 'Anitha', 38, 'Diabetes', 28000, 'Pending', NULL);
SET SQL_SAFE_UPDATES = 0;
select * from Patients 
where (age between 25 and 60) and 
disease in ("diabetes","asthma") and 
(status="pending" and dischargedate is null);


select PatientName as Patient,
BillAmount as Outstanding_Amount from Patients
where status='pending'
order by BillAmount desc limit 3;

select 
sum(BillAmount) as totalpendingbillamount,
avg(BillAmount) as avgpendingbillamount,
max(BillAmount) as highestbillamount,
count(*) from Patients where status='pending' and DischargeDate is null;


select PatientName from Patients
where PatientName like "_a%"
and disease not in('fever','asthma')
order by age desc;

update patients
set billamount=0.85*(billamount)
where age >=60 and status ='pending' and dischargedate is null;


insert into patients
values(211,'nandhini',42,'diabetes',32000,'pending',NULL);
select * from patients where status='pending' order by billamount desc;
SET SQL_SAFE_UPDATES = 1;




