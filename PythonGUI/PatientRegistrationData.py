import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Label
from HomeScreen import MainScreen
import connectDB
import datetime


class PatientRegistrationWindow(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent):
        super().__init__(parent)

        # set title
        self.title("Patient Registrations")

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
        PatientRegistrationWindow.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=PatientRegistrationWindow.image_tk)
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
        PatientRegId_label = tk.Label(
            self,
            text="Patient Registration Number:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        RoomNumber_label = tk.Label(
            self,
            text="Room Number:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        AdmitedON_label = tk.Label(
            self,
            text="Admited On:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        DischargeON_label = tk.Label(
            self,
            text="Discharge On:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        DiseaseID_label = tk.Label(
            self,
            text="Disease ID:",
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

        PatientRegId_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        RoomNumber_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        AdmitedON_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )
        DischargeON_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        DiseaseID_entry = tk.Entry(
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
            (PatientRegId_label, PatientRegId_entry),
            (RoomNumber_label, RoomNumber_entry),
            (AdmitedON_label, AdmitedON_entry),
            (DischargeON_label, DischargeON_entry),
            (DiseaseID_label, DiseaseID_entry),
        ]:
            label.grid(row=row, column=0, padx=10, pady=10)
            entry.grid(row=row, column=1, padx=10, pady=10)
            row += 1

        connection = connectDB.conn

        # create a function to handle the registration button click

        def register_PatientRegInfo():
            # Get the input data from the GUI
            PatientID = int(PatientID_entry.get())
            PatientRegId = int(PatientRegId_entry.get())
            RoomNumber = RoomNumber_entry.get()
            AdmitedON = datetime.date.today()
            DischargeON = DischargeON_entry.get()
            DiseaseID = int(DiseaseID_entry.get())

            # Insert the data into the database
            cursor = connection.cursor()
            query = "INSERT INTO PatientRegistration (PatientRegId,PatientID, RoomNumber, AdmitedON, DischargeON) VALUES (?,?,?,?,?)"
            cursor.execute(
                query,
                (
                    PatientRegId,
                    PatientID,
                    RoomNumber,
                    AdmitedON,
                    DischargeON,
                ),
            )
            connection.commit()

            cursor = connection.cursor()
            query = "INSERT INTO PatientRegistration_Has_Disease_relation (PatientRegId, DiseaseID) VALUES (?,?)"
            cursor.execute(query, (PatientRegId, DiseaseID))
            connection.commit()

            # Clear the input fields
            for e in [
                PatientID_entry,
                PatientRegId_entry,
                RoomNumber_entry,
                AdmitedON_entry,
                DischargeON_entry,
                DiseaseID_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Patient registered successfully!")

        def search_PatientRegInfo():
            # Get the search query from the GUI
            PatientID = PatientID_entry.get()

            # Search for the PatientRegistrationWindow in the database
            cursor = connection.cursor()
            query = "SELECT A.*,B.DiseaseID FROM PatientRegistration AS A INNER JOIN PatientRegistration_Has_Disease_relation AS B ON A.PatientRegId = B.PatientRegId WHERE A.PatientID = ?"
            cursor.execute(query, (PatientID,))
            row = cursor.fetchone()

            # Display the search results in the GUI
            if row:
                (
                    PatientRegId,
                    PatientID,
                    RoomNumber,
                    AdmitedON,
                    DischargeON,
                    DiseaseID,
                ) = row

                PatientID_entry.delete(0, tk.END)
                PatientID_entry.insert(0, PatientID)

                PatientRegId_entry.delete(0, tk.END)
                PatientRegId_entry.insert(0, PatientRegId)

                RoomNumber_entry.delete(0, tk.END)
                RoomNumber_entry.insert(0, RoomNumber)

                AdmitedON_entry.delete(0, tk.END)
                AdmitedON_entry.insert(0, AdmitedON)

                DischargeON_entry.delete(0, tk.END)
                DischargeON_entry.insert(0, DischargeON)

                DiseaseID_entry.delete(0, tk.END)
                DiseaseID_entry.insert(0, DiseaseID)

            else:
                messagebox.showerror("Error", "Patient ID not found!")

        # create a function to handle the update button click
        def update_PatientRegInfo():
            PatientID = int(PatientID_entry.get())
            PatientRegId = int(PatientRegId_entry.get())
            RoomNumber = RoomNumber_entry.get()
            AdmitedON = datetime.date.today()
            DischargeON = DischargeON_entry.get()
            DiseaseID = int(DiseaseID_entry.get())

            # update the PatientRegistrationWindow data in the database

            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE PatientRegistration
                SET  RoomNumber=?, AdmitedON=?, DischargeON=?
                WHERE PatientID=?
                """,
                (
                    RoomNumber,
                    AdmitedON,
                    DischargeON,
                    PatientID,
                ),
            )

            connection.commit()

            cursor = connection.cursor()
            query = "UPDATE PatientRegistration_Has_Disease_relation SET DiseaseID=? WHERE PatientRegId=?"
            cursor.execute(query, (DiseaseID, PatientRegId))
            connection.commit()

            # Clear the input fields
            for e in [
                PatientID_entry,
                PatientRegId_entry,
                RoomNumber_entry,
                AdmitedON_entry,
                DischargeON_entry,
                DiseaseID_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo(
                "Success", "Patient Registration data updated successfully!"
            )

            # create a function to handle the delete button click

        def delete_PatientRegInfo():
            # Get the input data from the GUI
            PatientID = int(PatientID_entry.get())
            PatientRegId = int(PatientRegId_entry.get())

            # Delete the data from the database
            cursor = connection.cursor()
            # First delete the corresponding entries from the PatientRegistration_Has_Disease_relation table
            query = "DELETE FROM PatientRegistration_Has_Disease_relation WHERE PatientRegId = ?"
            cursor.execute(query, (PatientRegId,))
            connection.commit()

            # Then delete the record from PatientRegistration
            cursor = connection.cursor()
            query = "DELETE FROM PatientRegistration WHERE PatientRegId = ?"
            cursor.execute(query, (PatientRegId,))
            connection.commit()

            # Clear the input fields
            for e in [
                PatientID_entry,
                PatientRegId_entry,
                RoomNumber_entry,
                AdmitedON_entry,
                DischargeON_entry,
                DiseaseID_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            messagebox.showinfo("Success", "Patient data deleted successfully!")

        # create buttons for registration, search, and update
        register_button = tk.Button(
            self, text="Register", command=register_PatientRegInfo, **button_style
        )
        search_button = tk.Button(
            self, text="Search", command=search_PatientRegInfo, **button_style
        )
        update_button = tk.Button(
            self, text="Update", command=update_PatientRegInfo, **button_style
        )
        delete_button = tk.Button(
            self, text="delete", command=delete_PatientRegInfo, **button_style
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
