import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Label
from HomeScreen import MainScreen
import connectDB
import datetime


class patient(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Patient")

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
        patient.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=patient.image_tk)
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

        PatientID_label = tk.Label(
            self,
            text="Patient ID:",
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
        phone_number_label = tk.Label(
            self,
            text="Phone Number:",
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
        blood_group_label = tk.Label(
            self,
            text="Blood Group:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        email_label = tk.Label(
            self,
            text="Email ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        patient_reg_num_label = tk.Label(
            self,
            text="Patient Registeration Number:",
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
        weight_label = tk.Label(
            self,
            text="Weight:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        height_label = tk.Label(
            self,
            text="Height:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        # create entry fields for each label
        entry_width = 30  # set the width of the entry fields
        entry_font = ("Roboto", 19)  # set font size and type
        PatientID_entry = tk.Entry(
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
        phone_number_entry = tk.Entry(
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
        blood_group_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        email_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        patient_reg_num_entry = tk.Entry(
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
        weight_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        height_entry = tk.Entry(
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
            (PatientID_label, PatientID_entry),
            (fname_label, fname_entry),
            (mname_label, mname_entry),
            (lname_label, lname_entry),
            (address_label, address_entry),
            (phone_number_label, phone_number_entry),
            (dob_label, dob_entry),
            (blood_group_label, blood_group_entry),
            (email_label, email_entry),
            (patient_reg_num_label, patient_reg_num_entry),
            (gender_label, gender_entry),
            (weight_label, weight_entry),
            (height_label, height_entry),
        ]:
            label.grid(row=row, column=0, padx=10, pady=10)
            entry.grid(row=row, column=1, padx=10, pady=10)
            row += 1

        connection = connectDB.conn

        # create a function to handle the registration button click

        def register_patient():
            # Get the input data from the GUI
            PatientID = int(PatientID_entry.get())
            Fname = fname_entry.get()
            Mname = mname_entry.get()
            lname = lname_entry.get()
            PatientAddress = address_entry.get()
            PhoneNumber = phone_number_entry.get()
            DOB = dob_entry.get()
            BloodGroup = blood_group_entry.get()
            EmailID = email_entry.get()
            Gender = gender_entry.get()
            PatientWeight = weight_entry.get()
            Height = height_entry.get()
            CreatedOn = datetime.date.today()
            SSN = None  # Set this to the appropriate value

            # Get the number of patients in the database
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM Patient")
            num_patients = cursor.fetchone()[0]

            # Generate the patient registration number
            PatientRegNum = f"REG-{num_patients+1:04}"

            # Insert the data into the database
            query = "INSERT INTO Patient (PatientID, Fname, Mname, lname, PatientAddress, PhoneNumber, DOB, BloodGroup, EmailID, PatientRegNum, Gender, PatientWeight, Height, CreatedOn, SSN) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
            cursor.execute(
                query,
                (
                    PatientID,
                    Fname,
                    Mname,
                    lname,
                    PatientAddress,
                    PhoneNumber,
                    DOB,
                    BloodGroup,
                    EmailID,
                    PatientRegNum,
                    Gender,
                    PatientWeight,
                    Height,
                    CreatedOn,
                    SSN,
                ),
            )
            connection.commit()

            # Clear the input fields
            for e in [
                PatientID_entry,
                fname_entry,
                mname_entry,
                lname_entry,
                address_entry,
                phone_number_entry,
                dob_entry,
                blood_group_entry,
                email_entry,
                gender_entry,
                weight_entry,
                height_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Patient registered successfully!")

        def search_patient():
            # Get the search query from the GUI
            patient_id = PatientID_entry.get()

            # Search for the patient in the database
            cursor = connection.cursor()
            query = "SELECT * FROM patient WHERE PatientID = ?"
            cursor.execute(query, (patient_id,))
            row = cursor.fetchone()

            # Display the search results in the GUI
            if row:
                (
                    PatientID,
                    Fname,
                    Mname,
                    lname,
                    PatientAddress,
                    PhoneNumber,
                    DOB,
                    BloodGroup,
                    EmailID,
                    PatientRegNum,
                    Gender,
                    PatientWeight,
                    Height,
                    CreatedOn,
                    SSN,
                ) = row

                PatientID_entry.delete(0, tk.END)
                PatientID_entry.insert(0, PatientID)

                fname_entry.delete(0, tk.END)
                fname_entry.insert(0, Fname)

                mname_entry.delete(0, tk.END)
                mname_entry.insert(0, Mname)

                lname_entry.delete(0, tk.END)
                lname_entry.insert(0, lname)

                address_entry.delete(0, tk.END)
                address_entry.insert(0, PatientAddress)

                phone_number_entry.delete(0, tk.END)
                phone_number_entry.insert(0, PhoneNumber)

                dob_entry.delete(0, tk.END)
                dob_entry.insert(0, DOB)

                blood_group_entry.delete(0, tk.END)
                blood_group_entry.insert(0, BloodGroup)

                email_entry.delete(0, tk.END)
                email_entry.insert(0, EmailID)

                patient_reg_num_entry.delete(0, tk.END)
                patient_reg_num_entry.insert(0, PatientRegNum)

                gender_entry.delete(0, tk.END)
                gender_entry.insert(0, Gender)

                weight_entry.delete(0, tk.END)
                weight_entry.insert(0, PatientWeight)

                height_entry.delete(0, tk.END)
                height_entry.insert(0, Height)

            else:
                messagebox.showerror("Error", "Patient not found!")

        # create a function to handle the update button click
        def update_patient():
            PatientID = PatientID_entry.get()
            fname = fname_entry.get()
            mname = mname_entry.get()
            lname = lname_entry.get()
            address = address_entry.get()
            phone_number = phone_number_entry.get()
            dob = dob_entry.get()
            blood_group = blood_group_entry.get()
            email = email_entry.get()
            patient_reg_num = patient_reg_num_entry.get()
            gender = gender_entry.get()
            weight = weight_entry.get()
            height = height_entry.get()

            # update the patient data in the database

            cursor = connection.cursor()
            # , , , , , , , , , , , , CreatedOn, SSN
            cursor.execute(
                """
                UPDATE patient
                SET Fname=?, Mname=?, lname=?, PatientAddress=?, PhoneNumber=?, DOB=?, BloodGroup=?, EmailID=?, PatientRegNum=?, Gender=?, PatientWeight=?, Height=?
                WHERE PatientID=?
                """,
                (
                    fname,
                    mname,
                    lname,
                    address,
                    phone_number,
                    dob,
                    blood_group,
                    email,
                    patient_reg_num,
                    gender,
                    weight,
                    height,
                    PatientID,
                ),
            )

            connection.commit()

            # clear the entry fields
            for entry in [
                PatientID_entry,
                fname_entry,
                mname_entry,
                lname_entry,
                address_entry,
                phone_number_entry,
                dob_entry,
                blood_group_entry,
                email_entry,
                patient_reg_num_entry,
                gender_entry,
                weight_entry,
                height_entry,
            ]:
                entry.delete(0, tk.END)
            # show a success message
            tk.messagebox.showinfo("Success", "Patient data updated successfully!")

        # create a function to handle the delete button click
        def delete_patient():
            from PatientsData import PatientsDataWindow

            # Get the input data from the GUI
            PatientID = int(PatientID_entry.get())

            # Delete the data from the database
            cursor = connection.cursor()
            query = "DELETE FROM Patient WHERE PatientID = ?"
            cursor.execute(query, (PatientID,))
            connection.commit()

            # Clear the input fields
            for e in [
                PatientID_entry,
                fname_entry,
                mname_entry,
                lname_entry,
                address_entry,
                phone_number_entry,
                dob_entry,
                blood_group_entry,
                email_entry,
                patient_reg_num_entry,
                gender_entry,
                weight_entry,
                height_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Patient deleted successfully!")

        # create buttons for registration, search, and update
        register_button = tk.Button(
            self, text="Register", command=register_patient, **button_style
        )
        search_button = tk.Button(
            self, text="Search", command=search_patient, **button_style
        )
        update_button = tk.Button(
            self, text="Update", command=update_patient, **button_style
        )
        delete_button = tk.Button(
            self, text="delete", command=delete_patient, **button_style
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

        Home_button = tk.Button(
            self, text="Back", command=self.launch_home, **button_style
        )
        Home_button.grid(row=15, column=0, padx=10, pady=10)

        def exit_app():
            self.destroy()
            sys.exit()

        exit_button = tk.Button(self, text="Exit", command=exit_app, **button_style)
        exit_button.grid(row=15, column=1, padx=10, pady=10)

    def launch_home(self):
        self.destroy()
        MainScreen(self)
