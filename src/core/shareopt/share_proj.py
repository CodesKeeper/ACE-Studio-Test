import os
from leanproAuto import RunSettings, QtAuto


def share_proj():
    RunSettings.set({"reportSteps": True})

    model_qt = QtAuto.loadModel(os.path.dirname(os.path.realpath(__file__)) + "../../model/ace_studio.tmodel")

    # Launch application file"ACE_Studio"
    QtAuto.winHookProcess("ACE Studio.exe")

    # Click "textLbl"
    model_qt.getLabel("textLbl").click(2, 17)

    # Click "continueBtn"
    model_qt.getButton("continueBtn").click()


if __name__ == "__main__":

    share_proj()