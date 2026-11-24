# main.py

from modules.health_logic import PatientLogic
from modules.health_gui import PatientGUI

def main():
    logic = PatientLogic()
    app = PatientGUI(logic)

    app.mainloop()

if __name__ == "__main__":
    main()