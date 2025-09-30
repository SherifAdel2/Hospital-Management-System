import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Label
from HomeScreen import MainScreen
import connectDB
import datetime


class EmployeeCredentialsWindow(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Employee Credentials")

        # get the dimensions of the screen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        # set the size of the self to fit the screen
        self.geometry("%dx%d+0+0" % (screen_width, screen_height))

        # make the self fullscreen and steal focus
        self.state("zoomed")

        # load the image
        image = Image.open("1.png")
        image = image.resize((screen_width, screen_height), Image.LANCZOS)

        # create a PhotoImage object from the image
        EmployeeCredentialsWindow.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=EmployeeCredentialsWindow.image_tk)
        self.label.place(x=0, y=0, relwidth=1, relheight=1)

        # define the custom style for the buttons
        button_style = {
            "foreground": "#000000",
            "background": "#34b357",
            "font": ("Helvetica", 26, "bold"),
            "width": 10,
            "borderwidth": 1,
            "relief": "solid",
            "height": 1,
        }
        # configure the grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        # create labels for each field
        font = ("Helvetica", 19)  # set font size and type
        justify = "center"  # set text alignment to center

        EmployeeID_label = tk.Label(
            self,
            text="Employee ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        EmpPhoneNumber_label = tk.Label(
            self,
            text="PhoneNumber:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        EmailID_label = tk.Label(
            self,
            text="Email:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        Password_label = tk.Label(
            self,
            text="Password:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        CreatedBy_label = tk.Label(
            self,
            text="Created By:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        CreatedOn_label = tk.Label(
            self,
            text="Created On:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        # create entry fields for each label
        entry_width = 30  # set the width of the entry fields
        entry_font = ("Roboto", 19)  # set font size and type
        EmployeeID_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        EmpPhoneNumber_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        EmailID_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        Password_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        CreatedBy_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        CreatedOn_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        # place labels and entry fields in the self
        row = 0
        for label, entry in [
            (EmployeeID_label, EmployeeID_entry),
            (EmpPhoneNumber_label, EmpPhoneNumber_entry),
            (EmailID_label, EmailID_entry),
            (Password_label, Password_entry),
            (CreatedBy_label, CreatedBy_entry),
            (CreatedOn_label, CreatedOn_entry),
        ]:
            label.grid(row=row, column=0, padx=10, pady=10)
            entry.grid(row=row, column=1, padx=10, pady=10)
            row += 1

        connection = connectDB.conn

        # create a function to handle the registration button click

        def register_EmployeeCredentials():
            # Get the input data from the GUI
            EmployeeID = int(EmployeeID_entry.get())
            EmpPhoneNumber = int(EmpPhoneNumber_entry.get())
            EmailID = EmailID_entry.get()
            Password = Password_entry.get()
            CreatedBy = CreatedBy_entry.get()
            CreatedOn = datetime.date.today()

            # Insert the data into the database
            cursor = connection.cursor()
            query = "INSERT INTO Employee (EmployeeID,EmpPhoneNumber, EmailID, Password, CreatedBy, CreatedOn) VALUES (?,?,?,?,?,?)"
            cursor.execute(
                query,
                (
                    EmployeeID,
                    EmpPhoneNumber,
                    EmailID,
                    Password,
                    CreatedBy,
                    CreatedOn,
                ),
            )
            connection.commit()

            # Clear the input fields
            for e in [
                EmployeeID_entry,
                EmpPhoneNumber_entry,
                EmailID_entry,
                Password_entry,
                CreatedBy_entry,
                CreatedOn_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Employee registered successfully!")

        def search_EmployeeCredntials():
            # Get the search query from the GUI
            EmployeeID = EmployeeID_entry.get()

            # Search for the EmployeeCredentialsWindow in the database
            cursor = connection.cursor()
            query = "SELECT * FROM Employee WHERE EmployeeID = ?"
            cursor.execute(query, (EmployeeID,))
            row = cursor.fetchone()

            # Display the search results in the GUI
            if row:
                (
                    EmployeeID,
                    EmpPhoneNumber,
                    EmailID,
                    Password,
                    CreatedBy,
                    CreatedOn,
                ) = row

                EmployeeID_entry.delete(0, tk.END)
                EmployeeID_entry.insert(0, EmployeeID)

                EmpPhoneNumber_entry.delete(0, tk.END)
                EmpPhoneNumber_entry.insert(0, EmpPhoneNumber)

                EmailID_entry.delete(0, tk.END)
                EmailID_entry.insert(0, EmailID)

                Password_entry.delete(0, tk.END)
                Password_entry.insert(0, Password)

                CreatedBy_entry.delete(0, tk.END)
                CreatedBy_entry.insert(0, CreatedBy)

                CreatedOn_entry.delete(0, tk.END)
                CreatedOn_entry.insert(0, CreatedOn)

            else:
                messagebox.showerror("Error", "Employee ID not found!")

        # create a function to handle the update button click
        def update_EmployeeCredntials():
            EmployeeID = EmployeeID_entry.get()
            EmpPhoneNumber = EmpPhoneNumber_entry.get()
            EmailID = EmailID_entry.get()
            Password = Password_entry.get()
            CreatedBy = CreatedBy_entry.get()
            CreatedOn = CreatedOn_entry.get()

            # update the EmployeeCredentialsWindow data in the database

            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE Employee
                SET  EmpPhoneNumber=?,EmailID=?, Password=?, CreatedBy=?, CreatedOn=?
                WHERE EmployeeID=?
                """,
                (
                    EmpPhoneNumber,
                    EmailID,
                    Password,
                    CreatedBy,
                    CreatedOn,
                    EmployeeID,
                ),
            )

            connection.commit()

            # Clear the input fields
            for e in [
                EmployeeID_entry,
                EmpPhoneNumber_entry,
                EmailID_entry,
                Password_entry,
                CreatedBy_entry,
                CreatedOn_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Employee data updated successfully!")

        # create a function to handle the delete button click
        def delete_EmployeeCredentials():
            # Get the input data from the GUI
            EmployeeID = int(EmployeeID_entry.get())

            # Delete the data from the database
            cursor = connection.cursor()
            query = "DELETE FROM Employee WHERE EmployeeID = ?"
            cursor.execute(query, (EmployeeID,))
            connection.commit()

            # Clear the input fields
            for e in [
                EmployeeID_entry,
                EmpPhoneNumber_entry,
                EmailID_entry,
                Password_entry,
                CreatedBy_entry,
                CreatedOn_entry,
                CreatedOn_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            messagebox.showinfo("Success", "Employee data deleted successfully!")

        # create buttons for registration, search, and update
        register_button = tk.Button(
            self, text="Register", command=register_EmployeeCredentials, **button_style
        )
        search_button = tk.Button(
            self, text="Search", command=search_EmployeeCredntials, **button_style
        )
        update_button = tk.Button(
            self, text="Update", command=update_EmployeeCredntials, **button_style
        )
        delete_button = tk.Button(
            self, text="delete", command=delete_EmployeeCredentials, **button_style
        )

        register_button.grid(
            row=14,
            column=0,
            padx=10,
            pady=10,
        )
        search_button.grid(
            row=14,
            column=1,
            padx=10,
            pady=10,
        )
        update_button.grid(
            row=14,
            column=2,
            padx=10,
            pady=10,
        )
        delete_button.grid(
            row=14,
            column=3,
            padx=10,
            pady=10,
        )

        back_button = tk.Button(
            self, text="Back", command=self.launch_home, **button_style
        )
        back_button.grid(row=15, column=0, padx=10, pady=10)

    def launch_home(self):
        self.destroy()
        MainScreen(self)
