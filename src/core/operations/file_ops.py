import os
from leanproAuto import Util

def new_proj(model_qt) -> None:
    """
    New project.

    Args:
        model_qt: UI model object

    Returns:
        None

    Notes:
        save the project before execution
    """

    # open MenuBarItem "File"
    model_qt.getMenuBarItem("File").open()

    # Hover mouse on "New_Project"
    model_qt.getMenuItem("New_Project").hover()

    # click MenuItem "New_Project"
    model_qt.getMenuItem("New_Project").click()

    # don't save project
    if model_qt.getButton("do_not_save").exists():
        model_qt.getButton("do_not_save").click()


def open_proj(model_qt, model_win, file_address_name) -> None:
    """
    Open the specified project.

    Args:
        model_qt: UI model object of Qt
        model_win: UI model object of Windows
        file_address_name(str): the address of the acep file
        (e.g., "D:/project/my_music.acep")

    Returns:
        None

    Notes:
        save the project before execution
    """

    # open MenuBarItem "File"
    model_qt.getMenuBarItem("File").click()

    # Hover mouse on "New_Project"
    # model_qt.getMenuItem("New_Project").hover()

    # click MenuItem "Open_Project"
    model_qt.getMenuItem("Open_Project").click()

    # Util.delay(1000)
    # Click "filename_input"
    model_win.getEdit("open_file_name").click(51, 1)

    # Set value to be file_name
    model_win.getEdit("open_file_name").set(os.path.normpath(file_address_name))

    # Click "open_proj"
    model_win.getButton("open_proj").click()

    # do not save
    if model_qt.getButton("do_not_save").exists():
        model_qt.getButton("do_not_save").click()


def save_proj(model_qt, model_win, file_address_name) -> None:
    """
    Save the proj.

    Args:
        model_qt: UI model object of Qt
        model_win: UI model object of Windows
        file_address_name(str): the storage location and name of the project
        (e.g., "C:/Users/xxx/Desktop/my_music.acep")

    Returns:
        None
    """

    # open MenuBarItem "File"
    model_qt.getMenuBarItem("File").open()

    # click MenuItem "Save_Project"
    model_qt.getMenuItem("Save_Project").click()

    if model_win.getWindow("Save_Project_As").exists():
        # Click "file_name"
        model_win.getEdit("save_file_name").click(108, 4)

        # Set value
        model_win.getEdit("save_file_name").set(os.path.normpath(file_address_name))

        # Click "save_proj"
        model_win.getButton("save_proj").click()


def save_as_proj(model_qt, model_win, file_address_name) -> None:
    """
    Save as the proj.

    Args:
        model_qt: UI model object of Qt
        model_win: UI model object of Windows
        file_address_name(str): the storage location and name of the project
        (e.g., "C:/Users/xxx/Desktop/my_music.acep")

    Returns:
        None
    """

    # open MenuBarItem "File"
    model_qt.getMenuBarItem("File").open()

    # click MenuItem "Save_as"
    model_qt.getMenuItem("Save_as").click()

    # Click "file_name_input"
    model_win.getEdit("save_file_name").click(203, 1)

    # Set value
    model_win.getEdit("save_file_name").set(os.path.normpath(file_address_name))

    # Click "save_as_file"
    model_win.getButton("save_proj").click()


def collect_save_proj(model_qt, model_win, file_address_name) -> None:
    """
    Save as the proj.

    Args:
        model_qt: UI model object of Qt
        model_win: UI model object of Windows
        file_address_name(str): the storage location and name of the project

    Returns:
        None
    """

    # open MenuBarItem "File"
    model_qt.getMenuBarItem("File").open()

    # click MenuItem "Collect_all_files_and_save"
    model_qt.getMenuItem("Collect_all_files_and_save").click()

    # Click "file_name_input"
    model_win.getEdit("save_file_name").click(203, 1)

    # Set value
    model_win.getEdit("save_file_name").set(os.path.normpath(file_address_name))

    # Click "save_as_file"
    model_win.getButton("save_proj").click()