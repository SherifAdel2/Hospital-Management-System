import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Canvas
from tkinter import Label
from HomeScreen import MainScreen
import connectDB


class PatientsDataWindow(tk.Toplevel):
    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Patients Data")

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

        self.button_PatientPersonalInfo = tk.Button(
            self,
            text="Patient Personal Information",
            command=self.launch_PatientsPersonalData,
            compound="center",
            **self.button_style
        )
        self.button_PatientPersonalInfo.grid(
            row=1, column=0, padx=10, pady=10, sticky="nsew"
        )

        # Create the Patients button
        self.button_PatientRegistration = tk.Button(
            self,
            text="Patient Registration",
            compound="center",
            command=self.launch_PatientRegistrationData,
            **self.button_style
        )
        self.button_PatientRegistration.grid(
            row=1, column=1, padx=10, pady=10, sticky="nsew"
        )

        # Create the Home button
        back_button = tk.Button(
            self, text="Back", command=self.launch_home, **self.button_style
        )
        back_button.grid(row=1, column=2, padx=10, pady=10)

    def launch_home(self):
        self.destroy()
        MainScreen(self)

    def launch_PatientsPersonalData(self):
        from patients import patient

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = patient(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_PatientRegistrationData(self):
        from PatientRegistrationData import PatientRegistrationWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = PatientRegistrationWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)
        # Restore the current window
        self.deiconify()

        self.state("zoomed")
