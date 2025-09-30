import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Canvas
from tkinter import Label
from HomeScreen import MainScreen
import connectDB


class EmployeeDataWindow(tk.Toplevel):
    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Employee")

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

        self.button_EmployeePersonalInfo = tk.Button(
            self,
            text="Employee Data",
            command=self.launch_EmployeePersonalInfo,
            compound="center",
            **self.button_style
        )
        self.button_EmployeePersonalInfo.grid(
            row=1, column=0, padx=10, pady=10, sticky="nsew"
        )

        self.button_EmpCredentials = tk.Button(
            self,
            text="Employee Credentials",
            compound="center",
            command=self.launch_EmployeeCredentials,
            **self.button_style
        )
        self.button_EmpCredentials.grid(
            row=1, column=1, padx=10, pady=10, sticky="nsew"
        )

        # Create the Back button
        back_button = tk.Button(
            self, text="Back", command=self.Go_back, **self.button_style
        )
        back_button.grid(row=1, column=2, padx=10, pady=10)

    def Go_back(self):
        self.destroy()
        MainScreen(self)

    def launch_EmployeePersonalInfo(self):
        from EmployeePersonalData import EmployeePersonalInfoWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the EmployeePersonalInfoWindow class as a child of the main window
        new_window = EmployeePersonalInfoWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)

        # Restore the current window
        self.deiconify()

        self.state("zoomed")

    def launch_EmployeeCredentials(self):
        from EmployeeCredentials import EmployeeCredentialsWindow

        # Withdraw the current window
        self.withdraw()

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = EmployeeCredentialsWindow(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)
        # Restore the current window
        self.deiconify()

        self.state("zoomed")
