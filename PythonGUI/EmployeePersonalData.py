import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Label
from HomeScreen import MainScreen
import connectDB


class EmployeePersonalInfoWindow(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Employees Personal Informations")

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
        EmployeePersonalInfoWindow.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=EmployeePersonalInfoWindow.image_tk)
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
        SSN_label = tk.Label(
            self,
            text="SSN ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        fname_label = tk.Label(
            self,
            text="First Name:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        mname_label = tk.Label(
            self,
            text="Middle Name:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        lname_label = tk.Label(
            self,
            text="Last Name:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        address_label = tk.Label(
            self,
            text="Address:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        DerpartmentID_label = tk.Label(
            self,
            text="Derpartment ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        gender_label = tk.Label(
            self,
            text="Gender:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        dob_label = tk.Label(
            self,
            text="Date of Birth:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        RoleID_label = tk.Label(
            self,
            text="Role ID:",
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

        SSN_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        fname_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        mname_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        lname_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        address_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        DerpartmentID_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        gender_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        dob_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        RoleID_entry = tk.Entry(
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
            (SSN_label, SSN_entry),
            (fname_label, fname_entry),
            (mname_label, mname_entry),
            (lname_label, lname_entry),
            (address_label, address_entry),
            (DerpartmentID_label, DerpartmentID_entry),
            (gender_label, gender_entry),
            (dob_label, dob_entry),
            (RoleID_label, RoleID_entry),
        ]:
            label.grid(row=row, column=0, padx=10, pady=10)
            entry.grid(row=row, column=1, padx=10, pady=10)
            row += 1

        connection = connectDB.conn

        # create a function to handle the registration button click

        def register_EmployeePersonalInfo():
            # Get the input data from the GUI
            EmployeeID = int(EmployeeID_entry.get())
            SSN = int(SSN_entry.get())
            Fname = fname_entry.get()
            Mname = mname_entry.get()
            lname = lname_entry.get()
            Address = address_entry.get()
            DerpartmentID = DerpartmentID_entry.get()
            Gender = gender_entry.get()
            DOB = dob_entry.get()
            RoleID = RoleID_entry.get()

            # Insert the data into the database
            cursor = connection.cursor()
            query = "INSERT INTO EmployeeDetails (EmployeeID,SSN, Fname, Mname, Lname, EmployeeAddress, DerpartmentID,Gender, DOB,RoleID) VALUES (?,?,?,?,?,?,?,?,?,?)"
            cursor.execute(
                query,
                (
                    EmployeeID,
                    SSN,
                    Fname,
                    Mname,
                    lname,
                    Address,
                    DerpartmentID,
                    Gender,
                    DOB,
                    RoleID,
                ),
            )
            connection.commit()

            # Clear the input fields
            for e in [
                EmployeeID_entry,
                SSN_entry,
                fname_entry,
                mname_entry,
                lname_entry,
                address_entry,
                DerpartmentID_entry,
                gender_entry,
                dob_entry,
                RoleID_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Employee registered successfully!")

        def search_EmployeePersonalInfo():
            # Get the search query from the GUI
            EmployeeID = EmployeeID_entry.get()

            # Search for the EmployeePersonalInfoWindow in the database
            cursor = connection.cursor()
            query = "SELECT * FROM EmployeeDetails WHERE EmployeeID = ?"
            cursor.execute(query, (EmployeeID,))
            row = cursor.fetchone()

            # Display the search results in the GUI
            if row:
                (
                    EmployeeID,
                    SSN,
                    Fname,
                    Mname,
                    lname,
                    Address,
                    DerpartmentID,
                    Gender,
                    DOB,
                    RoleID,
                ) = row

                EmployeeID_entry.delete(0, tk.END)
                EmployeeID_entry.insert(0, EmployeeID)

                SSN_entry.delete(0, tk.END)
                SSN_entry.insert(0, EmployeeID)

                fname_entry.delete(0, tk.END)
                fname_entry.insert(0, Fname)

                mname_entry.delete(0, tk.END)
                mname_entry.insert(0, Mname)

                lname_entry.delete(0, tk.END)
                lname_entry.insert(0, lname)

                address_entry.delete(0, tk.END)
                address_entry.insert(0, Address)

                DerpartmentID_entry.delete(0, tk.END)
                DerpartmentID_entry.insert(0, DerpartmentID)

                gender_entry.delete(0, tk.END)
                gender_entry.insert(0, Gender)

                dob_entry.delete(0, tk.END)
                dob_entry.insert(0, DOB)

                RoleID_entry.delete(0, tk.END)
                RoleID_entry.insert(0, RoleID)

            else:
                messagebox.showerror("Error", "Employee ID not found!")

        # create a function to handle the update button click
        def update_EmployeePersonalInfo():
            EmployeeID = EmployeeID_entry.get()
            fname = fname_entry.get()
            mname = mname_entry.get()
            lname = lname_entry.get()
            address = address_entry.get()
            DerpartmentID = DerpartmentID_entry.get()
            gender = gender_entry.get()
            dob = dob_entry.get()
            RoleID = RoleID_entry.get()

            # update the EmployeePersonalInfoWindow data in the database

            cursor = connection.cursor()
            # , , , , , , , , , , , , CreatedOn, SSN
            cursor.execute(
                """
                UPDATE EmployeeDetails
                SET  Fname=?, Mname=?, lname=?, EmployeeAddress=?, DerpartmentID=?,Gender=?, DOB=?, RoleID=?
                WHERE EmployeeID=?
                """,
                (
                    fname,
                    mname,
                    lname,
                    address,
                    DerpartmentID,
                    gender,
                    dob,
                    RoleID,
                    EmployeeID,
                ),
            )

            connection.commit()

            # clear the entry fields
            for entry in [
                EmployeeID_entry,
                SSN_entry,
                fname_entry,
                mname_entry,
                lname_entry,
                address_entry,
                DerpartmentID_entry,
                gender_entry,
                dob_entry,
                RoleID_entry,
            ]:
                entry.delete(0, tk.END)
            # show a success message
            tk.messagebox.showinfo("Success", "Employee data updated successfully!")

        # create a function to handle the delete button click
        def delete_EmployeePersonalInfo():
            # Get the input data from the GUI
            EmployeeID = int(EmployeeID_entry.get())

            # Delete the data from the database
            cursor = connection.cursor()
            query = "DELETE FROM EmployeeDetails WHERE EmployeeID = ?"
            cursor.execute(query, (EmployeeID,))
            connection.commit()

            # Clear the input fields
            for e in [
                EmployeeID_entry,
                SSN_entry,
                fname_entry,
                mname_entry,
                lname_entry,
                address_entry,
                DerpartmentID_entry,
                gender_entry,
                dob_entry,
                RoleID_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            messagebox.showinfo("Success", "Employee data deleted successfully!")

        # create buttons for registration, search, and update
        register_button = tk.Button(
            self, text="Register", command=register_EmployeePersonalInfo, **button_style
        )
        search_button = tk.Button(
            self, text="Search", command=search_EmployeePersonalInfo, **button_style
        )
        update_button = tk.Button(
            self, text="Update", command=update_EmployeePersonalInfo, **button_style
        )
        delete_button = tk.Button(
            self, text="delete", command=delete_EmployeePersonalInfo, **button_style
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
