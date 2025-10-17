import os
import sys

from leanproAuto import RunSettings, QtAuto
from PySide6.QtWidgets import QApplication
from utils.automation_manager import AutomationManager
from ui.main_window import MyWindow


def initialize_automation() -> AutomationManager:
    """
    Initialize the automation environment.

    Returns:
        AutomationManager: The initialized automation manager.
    """
    RunSettings.set({"slowMo": 100, "reportSteps": True})

    model_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "core", "model", "ace_studio.tmodel")

    QtAuto.winHookProcess("ACE Studio.exe")

    # create automation manager and initialize models
    automation_manager = AutomationManager()

    automation_manager.initialize_models(model_path)

    return automation_manager


def main() -> None:
    app = QApplication(sys.argv)

    # initialize automation manager
    automation_manager = initialize_automation()

    # create main window and pass automation manager
    win = MyWindow(automation_manager)
    win.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
