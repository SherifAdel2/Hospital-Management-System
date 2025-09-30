import pyodbc
import tkinter as tk
from tkinter import messagebox, simpledialog


def get_db_connection():
    while True:  # for retry
        driver = "{ODBC Driver 18 for SQL Server}"
        root = tk.Tk()
        root.withdraw()
        server_database = simpledialog.askstring(
            "Server and Database Name",
            "Enter server and database name separated by a comma (,):",
        )
        if server_database:
            server, database = server_database.split(",")
            try:
                conn = pyodbc.connect(
                    "DRIVER="
                    + driver
                    + ";SERVER="
                    + server.strip()
                    + ";DATABASE="
                    + database.strip()
                    + ";Trusted_Connection=yes;"
                    + ";TrustServerCertificate=yes"
                )
                messagebox.showinfo("Success", "Connection successful")
                return conn
            except pyodbc.Error as e:
                messagebox.showerror("Error", str(e))
        else:
            messagebox.showerror(
                "Error", "Server name or database name cannot be empty."
            )
        retry = messagebox.askretrycancel(
            "Connection Error",
            "Could not establish connection. Do you want to retry?",
            icon="error",
        )
        if not retry:
            return None


conn = get_db_connection()
