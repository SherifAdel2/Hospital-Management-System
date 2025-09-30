Create Table Employee (EmployeeID INT NOT NULL, EmpPhoneNumber char(12),EmailID varchar(50),	Password varchar(50),CreatedBy varchar(50), CreatedOn DATE, PRIMARY KEY(EmployeeID));

Insert INTO Employee 
values(0,01020534506,'mohameddia@admin.com','1234','admin','2023-6-22');


Create Table EmployeeDetails (EmployeeID INT , EmployeeDetailsID INT NOT NULL,Fname Varchar(30),
Mname Varchar(30),lname Varchar(30),EmployeeAddress Varchar(150),DerpartmentID INT,Gender varchar(6),
DOB DATE,RoleID INT,Primary key (EmployeeDetailsID),Foreign KEY ( EmployeeID) REFERENCES Employee(EmployeeID));





Create table Role (RoleID INT NOT NULL, RoleDesc varchar(200), Primary Key(RoleID));


ALTER TABLE EmployeeDetails ADD constraint c1 FOREIGN KEY (RoleID) REFERENCES role(RoleID);

Create Table Department (DerpartmentID INT not null, DepartmentName varchar (50),ManagerID INT, Primary key (DerpartmentID), FOREIGN KEY (ManagerID) REFERENCES Employee(EmployeeID));

ALTER TABLE EmployeeDetails ADD constraint c2 FOREIGN KEY (DerpartmentID) REFERENCES Department(DerpartmentID);


Create TAble Patient (PatientID INT NOT NULL, Fname Varchar(30),
Mname Varchar(30),lname Varchar(30),PatientAddress Varchar(150),PhoneNumber char(12),
DOB DATE,BloodGroup varchar(3),EmailID varchar(50),PatientRegNum varchar(20),Gender varchar(6),
PatientWeight varchar(3),Height varchar(3),CreatedOn DATE,EmployeeDetailsID INT, PRIMARY KEY(PatientID),
Foreign KEY (EmployeeDetailsID) REFERENCES EmployeeDetails(EmployeeDetailsID));

Create table PatientRegistration(PatientRegId INT NOT NULL, PatientID INT,RoomNumber INT, AdmitedON DATE, DischargeON DATE
,PRIMARY KEY (PatientRegId), FOREIGN KEY (PatientID) REFERENCES Patient(PatientID));

create TABLE Disease(DiseaseID INT NOT NULL, Name varchar(30), PRIMARY KEY (DiseaseID));

CREATE TABLE PatientRegistration_Has_Disease_relation ( PatientRegId INT NOT NULL, DiseaseID INT NOT NULL,
PRIMARY KEY (PatientRegId,DiseaseID), FOREIGN KEY(PatientRegId) REFERENCES PatientRegistration(PatientRegId), 
FOREIGN KEY(DiseaseID) REFERENCES Disease(DiseaseID));

CREATE TABLE LabTest (LabTestID INT NOT NULL, TestName VARCHAR (100), PatientLabReportID INT, 
PRIMARY KEY(LabTestID));

CREATE TABLE PatientReport (PatientLabReportID INT NOT NULL ,PatientRegId INT, 
LabTestID INT, TestValue VARCHAR(50), Comment varchar(200), PRIMARY KEY(PatientLabReportID), 
FOREIGN KEY (PatientRegId) REFERENCES PatientRegistration(PatientRegId),
FOREIGN KEY (LabTestID) REFERENCES LabTest(LabTestID));

ALTER TABLE LabTest ADD constraint c3 FOREIGN KEY (PatientLabReportID) REFERENCES PatientReport(PatientLabReportID);

CREATE TABLE Receipt (ReceiptID INT NOT NULL, ReciptDate DATE,Amount varchar(6),PaymentType varchar(20),PatientRegId INT, 
primary key (ReceiptID),Foreign key (PatientRegId) REFERENCES PatientRegistration(PatientRegId));




Insert into Department
values (1,'Eyes',0);

insert into role
values (0 ,'Admin');

Insert INTO EmployeeDetails 
values (0,0,'Mohamed', 'Deia', 'Gouida','123cairo',1,'Male','2002-1-3',0);
select * from EmployeeDetails;

