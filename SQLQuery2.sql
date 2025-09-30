-------------------------------------------------------
                   -- Table Creation --
-------------------------------------------------------

create table Patient
 
(
PatientID int not null primary key , 
FullName varchar(45) not null ,
PhoneNumber varchar(45) not null ,
Address varchar(45) not null ,
Gender varchar(45) not null ,
DOB datetime not null ,
Emai varchar(45)  ,
BloodGroup varchar(45) ,
PatientRegNum varchar(45) ,
Height varchar(45) ,
Weight varchar(45) ,
CreatedOn Datetime ,

)
drop table Patient ;
create table EmployeeDetails

(
EmployeeID int not null primary key , 
EmployeeName varchar(45) not null ,
DerpartmentID int not null ,
Address varchar(45) not null ,
Gender varchar(45) not null ,
DOB Date not null ,
RoleID int not null ,
StartDate DATE 

)
create table Role

(
RoleID int not null primary key , 
RoleDesc varchar(45) not null ,


)
create table Employee

(
EmployeeID  int not null primary key , 
EmpPhoneNumber varchar(45) not null ,
DerpartmentID int not null ,
EmailID varchar(45) not null ,
Password varchar(45) not null ,
CreatedBy INT ,
CreatedOn DATETIME 

)
create table Department

(
DerpartmentID  int not null primary key , 
DepartmentName varchar(45) not null ,
ManagerID int not null 

)
create table Disease

(
DiseaseID  int not null primary key , 
Name varchar(45) not null 


)
create table PatientRegistration

(
PatientRegId  int not null primary key , 
PatientID int not null ,
AdmitedON Varchar(45),
DischargeON varchar(45),
roomnumber varchar(45)

)
create table PatientReport

(
PatientLabReportID  int not null primary key , 
PatientRegId int not null ,
LabTestID int not null,
TestValue varchar(45),
Comment varchar(100)

)
create table LabTest

(
LabTestID  int not null primary key , 
TestName varchar(45) not null 

)
create table PatientRegistration_has_diseses
(
PatientRegId int foreign key references PatientRegistration(PatientRegId),
DiseaseID int foreign key references Disease(DiseaseID)

)
create table Recipt 
(
ReciptID int not null primary key ,
Date Datetime not null ,
PatientRegId int not null foreign key references PatientRegistration(PatientRegId),
Amount Decimal(8 ,2) ,
PaymentType varchar(45),
)

------------------------------ RELATIONS CREATION --------------------------------

alter table EmployeeDetails
add constraint EMmployee__Empdetails__FK Foreign key (EmployeeID)  references Employee(EmployeeID) ;

alter table EmployeeDetails
add constraint Department__Empdetails__FK Foreign key (DerpartmentID)  references Department(DerpartmentID) ;

alter table EmployeeDetails
add constraint Role__Empdetails__FK Foreign key (RoleID)  references Role(RoleID) ;

alter table Patient
add EmployeeDID int  foreign key references  EmployeeDetails(EmployeeDetailsID) ;

alter table Patient
add constraint Empdetails__Patient__FK Foreign key (EmployeeDetailsID)  references EmployeeDetails(EmployeeDetailsID) ;


alter table PatientRegistration
add constraint Patient__PatientRegistration__FK Foreign key (PatientID)  references Patient(PatientID) ;

alter table PatientReport
add constraint PatientRegistration__PatientReport__FK Foreign key (PatientRegId)  references PatientRegistration(PatientRegId) ;

alter table LabTest
add constraint PatientReport__LabTest__FK Foreign key (PatientLabReportID)  references PatientReport(PatientLabReportID) ;

alter table Department
add constraint Employee__Department__FK Foreign key (ManagerID)  references Employee(EmployeeID) ;

alter table PatientReport 
add constraint Labtest_PatientReport_FK foreign key (LabTestID) references LabTest(LabTestID);
-------------------------------------------------------------------------
                              -- Testing --
-------------------------------------------------------------------------
Select ED.EmployeeName , ED.Gender ,ED.Address ,E.EmpPhoneNumber , E.EmailID ,D.DepartmentName , D.DerpartmentID ,D.ManagerID ,r.RoleDesc , R.RoleID
From Employee E
join EmployeeDetails ED
on (E.EmployeeID = ED.EmployeeDetailsID)
join Department D
on ED.DerpartmentID = D.DerpartmentID
join Role R 
on ED.RoleID=R.RoleID ;


Select P.FullName ,ED.EmployeeID ,ED.EmployeeName , P.Address ,ED.Address
From Patient P
Join EmployeeDetails ED
on P.EmployeeDID = ED.EmployeeDetailsID ;


Select  * 
From Patient P
join PatientRegistration PR
on P.PatientID = PR.PatientID 
JOIN PatientRegistration_has_diseses PRHD 
on PRHD.PatientRegId = PR.PatientRegId 
JOIN Disease D
on D.DiseaseID = PRHD.DiseaseID 
JOIN PatientReport PREP
ON PREP.PatientRegId = pr.PatientRegId 
JOIN LabTest LT
on LT.PatientLabReportID = PREP.PatientLabReportID 
JOIN Recipt REC 
ON REC.PatientRegId = PR.PatientRegId 
-------------------------------------------------------------------------
                              --Finish--
-------------------------------------------------------------------------
