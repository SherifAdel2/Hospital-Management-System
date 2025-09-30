import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Canvas
from tkinter import Label
from HomeScreen import MainScreen
import connectDB


class EmployeeWindow(tk.Toplevel):
    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Employee Main Window")

        # get the dimensions of the screen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        # set the size of the window to fit the screen
        self.geometry("%dx%d+0+0" % (screen_width, screen_height))

        # make the window fullscreen and steal focus
        self.state("zoomed")

        # load the image
        image = Image.open("1.png")
        image = image.resize((screen_width, screen_height), Image.LANCZOS)

        # create a PhotoImage object from the image
        self.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=self.image_tk)
        self.label.place(x=0, y=0, relwidth=1, relheight=1)

        # configure columns to have equal weight
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)

        # Define the custom style for the buttons
        self.button_style = {
            "foreground": "#000000",
            "background": "#34b357",
            "font": ("Helvetica", 22, "bold"),
            "width": 30,
            "borderwidth": 1,
            "relief": "solid",
            "height": 2,
        }

        self.button_EmpolyeeData = tk.Button(
            self,
            text="Employee's Data",
            command=self.launch_EmployeeData,
            compound="center",
            **self.button_style
        )
        self.button_EmpolyeeData.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_PatientData = tk.Button(
            self,
            text="Patient's Data",
            compound="center",
            command=self.launch_patientData,
            **self.button_style
        )
        self.button_PatientData.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_LabTest = tk.Button(
            self,
            text="Lab Tests",
            compound="center",
            command=self.launch_LabTest,
            **self.button_style
        )
        self.button_LabTest.grid(row=1, column=2, padx=10, pady=10, sticky="nsew")

        def exit_app():
            self.destroy()
            sys.exit()

        # Create the Exit button
        self.button_exit = tk.Button(
            self, text="Exit", command=exit_app, compound="center", **self.button_style
        )
        self.button_exit.grid(row=2, column=3, padx=10, pady=10, sticky="nsew")

        # Create the back button
        home_button = tk.Button(
            self, text="Back", command=self.launch_home, **self.button_style
        )
        home_button.grid(row=2, column=3, padx=10, pady=10)

        # Create the Patients button
        self.button_RoleData = tk.Button(
            self, text="Roles' Data", compound="center", **self.button_style
        )
        self.button_RoleData.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_DiseaseData = tk.Button(
            self,
            text="Diseases' Data",
            compound="center",
            command=self.launch_Disease,
            **self.button_style
        )
        self.button_DiseaseData.grid(row=2, column=1, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_RoleData = tk.Button(
            self,
            text="Roles' Data",
            compound="center",
            command=self.launch_Role,
            **self.button_style
        )
        self.button_RoleData.grid(row=1, column=4, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_PatientReport = tk.Button(
            self,
            text="Report Data",
            compound="center",
            command=self.launch_Report,
            **self.button_style
        )
        self.button_PatientReport.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_Department = tk.Button(
            self,
            text="Departments",
            compound="center",
            command=self.launch_Department,
            **self.button_style
        )
        self.button_Department.grid(row=1, column=3, padx=10, pady=10, sticky="nsew")

        # Create the Patients button
        self.button_Receipt = tk.Button(
            self,
            text="Receipt Data",
            compound="center",
            command=self.launch_Recipt,
            **self.button_style
        )
        self.button_Receipt.grid(row=2, column=2, padx=10, pady=10, sticky="nsew")

    def launch_home(self):
        self.destroy()
        MainScreen(self)

    def launch_EmployeeData(self):
        from EmployeeData import EmployeeDataWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = EmployeeDataWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_patientData(self):
        from PatientsData import PatientsDataWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = PatientsDataWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_LabTest(self):
        from LabTest import LabTestWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the LabTestWindow class as a child of the main window
        new_window = LabTestWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_Department(self):
        from Department import DepartmentWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the LabTestWindow class as a child of the main window
        new_window = DepartmentWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_Role(self):
        from Roles import RolesWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the LabTestWindow class as a child of the main window
        new_window = RolesWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_Report(self):
        from ReportData import PatientReport

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the LabTestWindow class as a child of the main window
        new_window = PatientReport(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_Disease(self):
        from DiseaseData import DiseaseWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the LabTestWindow class as a child of the main window
        new_window = DiseaseWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_Recipt(self):
        from Receipt import ReceiptWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the LabTestWindow class as a child of the main window
        new_window = ReceiptWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def authenticate(self, email, password):
        # create a connection to the database
        connect = connectDB.conn
        with connect:
            # create a cursor object
            cursor = connect.cursor()
            # execute a SELECT statement to retrieve the employee with the given email and password
            cursor.execute(
                "SELECT * FROM employee WHERE EmailID=? AND Password=?",
                (email, password),
            )
            # fetch the first row of the result set
            row = cursor.fetchone()
            # if the row is not None, the email and password are valid
            if row is not None:
                return True
            else:
                return False
