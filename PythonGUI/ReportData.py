import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Label
from HomeScreen import MainScreen
import connectDB
import datetime


class PatientReport(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Patient Report")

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
        PatientReport.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=PatientReport.image_tk)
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

        PatientRegId_label = tk.Label(
            self,
            text=" Patient Registration ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        TestValue_label = tk.Label(
            self,
            text="Test Value:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        PatientLabReportID_label = tk.Label(
            self,
            text="Patient Lab Report ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        Comment_label = tk.Label(
            self,
            text="Comment:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        # create entry fields for each label
        entry_width = 30  # set the width of the entry fields
        entry_font = ("Roboto", 19)  # set font size and type

        PatientRegId_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        TestValue_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        PatientLabReportID_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        Comment_entery = tk.Entry(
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
            (PatientRegId_label, PatientRegId_entry),
            (TestValue_label, TestValue_entry),
            (PatientLabReportID_label, PatientLabReportID_entry),
            (Comment_label, Comment_entery),
        ]:
            label.grid(row=row, column=0, padx=10, pady=10)
            entry.grid(row=row, column=1, padx=10, pady=10)
            row += 1

        connection = connectDB.conn

        # create a function to handle the registration button click

        def register_Report():
            # Get the input data from the GUI
            PatientRegId = int(PatientRegId_entry.get())
            TestValue = TestValue_entry.get()
            PatientLabReportID = PatientLabReportID_entry.get()
            Comment = Comment_entery.get()

            # Insert the data into the database
            cursor = connection.cursor()
            query = "INSERT INTO PatientReport (PatientLabReportID,PatientRegId, TestValue,Comment) VALUES (?,?,?,?)"
            cursor.execute(
                query,
                (PatientLabReportID, PatientRegId, TestValue, Comment),
            )
            connection.commit()

            # Clear the input fields
            for e in [
                PatientRegId_entry,
                TestValue_entry,
                PatientLabReportID_entry,
                Comment_entery,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Report registered successfully!")

        def search_Report():
            # Get the search query from the GUI
            PatientRegId = PatientRegId_entry.get()

            # Search for the PatientReport in the database
            cursor = connection.cursor()
            query = "SELECT * FROM PatientReport WHERE PatientRegId = ?"
            cursor.execute(query, (PatientRegId,))
            row = cursor.fetchone()

            # Display the search results in the GUI
            if row:
                (PatientLabReportID, PatientRegId, TestValue, Comment) = row

                PatientLabReportID_entry.delete(0, tk.END)
                PatientLabReportID_entry.insert(0, PatientLabReportID)

                PatientRegId_entry.delete(0, tk.END)
                PatientRegId_entry.insert(0, PatientRegId)

                TestValue_entry.delete(0, tk.END)
                TestValue_entry.insert(0, TestValue)

                Comment_entery.delete(0, tk.END)
                Comment_entery.insert(0, Comment)

            else:
                messagebox.showerror("Error", "Report ID not found!")

        # create a function to handle the update button click
        def update_Report():
            PatientRegId = PatientRegId_entry.get()
            TestValue = TestValue_entry.get()
            PatientLabReportID = PatientLabReportID_entry.get()
            Comment = Comment_entery.get()

            # update the PatientReport data in the database

            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE PatientReport
                SET   TestValue=?, Comment=?
                WHERE PatientRegId=?
                """,
                (
                    TestValue,
                    Comment,
                    PatientRegId,
                ),
            )

            connection.commit()

            # Clear the input fields
            for e in [
                PatientRegId_entry,
                TestValue_entry,
                PatientLabReportID_entry,
                Comment_entery,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Report data updated successfully!")

        # create a function to handle the delete button click
        def delete_Report():
            # Get the input data from the GUI
            PatientRegId = int(PatientRegId_entry.get())

            # Delete the data from the database
            cursor = connection.cursor()
            query = "DELETE FROM PatientReport WHERE PatientRegId = ?"
            cursor.execute(query, (PatientRegId,))
            connection.commit()

            # Clear the input fields
            for e in [
                PatientRegId_entry,
                TestValue_entry,
                PatientLabReportID_entry,
                Comment_entery,
            ]:
                e.delete(0, tk.END)

            # show a success message
            messagebox.showinfo("Success", "Report data deleted successfully!")

        # create buttons for registration, search, and update
        register_button = tk.Button(
            self, text="Register", command=register_Report, **button_style
        )
        search_button = tk.Button(
            self, text="Search", command=search_Report, **button_style
        )
        update_button = tk.Button(
            self, text="Update", command=update_Report, **button_style
        )
        delete_button = tk.Button(
            self, text="delete", command=delete_Report, **button_style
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
