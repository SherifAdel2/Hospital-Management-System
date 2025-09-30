from tkinter import Tk
from HomeScreen import MainScreen


if __name__ == "__main__":  # making this the main program
    root = Tk()
    root.withdraw()  # hide the root window
    MainScreen(root)  # launch the main window with root as parent
    root.mainloop()  # start the main event loop
