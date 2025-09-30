import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk
from tkinter import Canvas
from tkinter import Label
import sys


class MainScreen(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Home")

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
        MainScreen.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=MainScreen.image_tk)
        self.label.place(x=0, y=0, relwidth=1, relheight=1)

        # define the custom style for the buttons
        button_style = {
            "foreground": "#000000",
            "background": "#34b357",
            "font": ("Helvetica", 26, "bold"),
            "width": 30,
            "borderwidth": 1,
            "relief": "solid",
            "height": 2,
        }
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        # create the buttons
        employee_button = tk.Button(
            self, text="Employee", command=self.launch_employee, **button_style
        )
        employee_button.grid(row=0, column=0, padx=10, pady=10)

        patient_button = tk.Button(
            self, text="Patient", command=self.launch_patient, **button_style
        )
        patient_button.grid(row=0, column=1, padx=10, pady=10)

        def exit_app():
            self.destroy()
            sys.exit()

        exit_button = tk.Button(self, text="Exit", command=exit_app, **button_style)
        exit_button.grid(row=0, column=2, padx=10, pady=10)

    def launch_employee(self):
        from Employee import EmployeeWindow

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = EmployeeWindow(self)
        # ask for a Email and password in a single messagebox
        credentials = simpledialog.askstring(
            "Login",
            "Enter your Email and password separated by a comma (,):",
        )

        if credentials:
            Email, password = credentials.split(",")
            # pass the Email and password to the EmployeeWindow instance
            authenticated = new_window.authenticate(Email.strip(), password.strip())

            if authenticated:
                # Withdraw the current window
                self.withdraw()
                # make the new window a modal dialog box by calling the wait_window method
                self.wait_window(new_window)

                # Restore the current window
                self.deiconify()

                self.state("zoomed")

            else:
                messagebox.showerror("Error", "Invalid Email or password")
                new_window.destroy()
        else:
            messagebox.showerror("Error", "Username or password cannot be empty.")
            new_window.destroy()

    def launch_patient(self):
        from patientsRestrictiedAccess import patient

        self.withdraw()

        # create a new instance of the EmployeeWindow class as a child of the main window
        new_window = patient(self)

        # make the new window a modal dialog box by calling the wait_window method
        self.wait_window(new_window)
        # Restore the current window
        self.deiconify()
        self.state("zoomed")
