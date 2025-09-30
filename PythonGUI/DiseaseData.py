import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
from PIL import Image, ImageTk
from tkinter import Label
from HomeScreen import MainScreen
import connectDB
import datetime


class DiseaseWindow(tk.Toplevel):
    image_tk = None  # class-level attribute for the PhotoImage object

    def __init__(self, parent=None):
        super().__init__(parent)

        # set title
        self.title("Disease Data")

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
        DiseaseWindow.image_tk = ImageTk.PhotoImage(image)

        # create a Label widget to display the image
        self.label = Label(self, image=DiseaseWindow.image_tk)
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

        DiseaseID_label = tk.Label(
            self,
            text="Disease ID:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )
        name_label = tk.Label(
            self,
            text=" Disease Description:",
            font=font,
            justify=justify,
            bg="#34b357",
            fg="#000000",
        )

        # create entry fields for each label
        entry_width = 30  # set the width of the entry fields
        entry_font = ("Roboto", 19)  # set font size and type

        DiseaseID_entry = tk.Entry(
            self,
            width=entry_width,
            font=entry_font,
            bg="#00CFFF",
            fg="#000000",
            borderwidth=1,
        )

        name_entry = tk.Entry(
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
            (DiseaseID_label, DiseaseID_entry),
            (name_label, name_entry),
        ]:
            label.grid(row=row, column=0, padx=10, pady=10)
            entry.grid(row=row, column=1, padx=10, pady=10)
            row += 1

        connection = connectDB.conn

        # create a function to handle the registration button click

        def register_Disease():
            # Get the input data from the GUI
            DiseaseID = int(DiseaseID_entry.get())
            name = name_entry.get()

            # Insert the data into the database
            cursor = connection.cursor()
            query = "INSERT INTO Disease (DiseaseID,name) VALUES (?,?)"
            cursor.execute(
                query,
                (
                    DiseaseID,
                    name,
                ),
            )
            connection.commit()

            # Clear the input fields
            for e in [
                DiseaseID_entry,
                name_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Disease registered successfully!")

        def search_Disease():
            # Get the search query from the GUI
            DiseaseID = DiseaseID_entry.get()

            # Search for the DiseaseWindow in the database
            cursor = connection.cursor()
            query = "SELECT * FROM Disease WHERE DiseaseID = ?"
            cursor.execute(query, (DiseaseID,))
            row = cursor.fetchone()

            # Display the search results in the GUI
            if row:
                (
                    DiseaseID,
                    name,
                ) = row

                DiseaseID_entry.delete(0, tk.END)
                DiseaseID_entry.insert(0, DiseaseID)

                name_entry.delete(0, tk.END)
                name_entry.insert(0, name)

            else:
                messagebox.showerror("Error", "Disease ID not found!")

        # create a function to handle the update button click
        def update_Disease():
            DiseaseID = DiseaseID_entry.get()
            name = name_entry.get()

            # update the DiseaseWindow data in the database

            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE Disease
                SET  name=?
                WHERE DiseaseID=?
                """,
                (
                    name,
                    DiseaseID,
                ),
            )

            connection.commit()

            # Clear the input fields
            for e in [
                DiseaseID_entry,
                name_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            tk.messagebox.showinfo("Success", "Disease updated successfully!")

        # create a function to handle the delete button click
        def delete_Disease():
            # Get the input data from the GUI
            DiseaseID = int(DiseaseID_entry.get())

            # Delete the data from the database
            cursor = connection.cursor()
            query = "DELETE FROM Disease WHERE DiseaseID = ?"
            cursor.execute(query, (DiseaseID,))
            connection.commit()

            # Clear the input fields
            for e in [
                DiseaseID_entry,
                name_entry,
            ]:
                e.delete(0, tk.END)

            # show a success message
            messagebox.showinfo("Success", "Disease data deleted successfully!")

        # create buttons for registration, search, and update
        register_button = tk.Button(
            self, text="Register", command=register_Disease, **button_style
        )
        search_button = tk.Button(
            self, text="Search", command=search_Disease, **button_style
        )
        update_button = tk.Button(
            self, text="Update", command=update_Disease, **button_style
        )
        delete_button = tk.Button(
            self, text="delete", command=delete_Disease, **button_style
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
