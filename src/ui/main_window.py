import os
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Slot
from PySide6.QtGui import QIcon
from . import AutoTest


class MyWindow(QWidget):
    def __init__(self, automation_manager) -> None:
        super().__init__()
        self.ui = None
        self.automation = automation_manager
        self.setup_ui()

    def setup_ui(self) -> None:
        icon_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "resources", "auto-test.png")
        self.setWindowIcon(QIcon(icon_path))
        self.setGeometry(598, 360, 200, 200)
        self.ui = AutoTest.Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("ACE Studio Test")

    @Slot()
    def on_btn_new_proj_clicked(self) -> None:
        self.automation.new_proj()

    @Slot()
    def on_btn_open_proj_clicked(self) -> None:
        file_address_name = "D:/项目文件/爱丫爱丫/爱丫爱丫.acep"
        self.automation.open_proj(file_address_name)

    @Slot()
    def on_btn_save_proj_clicked(self) -> None:
        file_address_name = "C:/Users/lsy/Desktop/my_music.acep"
        self.automation.save_proj(file_address_name)

    @Slot()
    def on_btn_save_as_proj_clicked(self) -> None:
        file_address_name = "C:/Users/lsy/Desktop/my_music.acep"
        self.automation.save_as_proj(file_address_name)

    @Slot()
    def on_btn_collect_save_proj_clicked(self) -> None:
        file_address_name = "C:/Users/lsy/Desktop/my_music.acep"
        self.automation.collect_save_proj(file_address_name)

    @Slot()
    def on_btn_export_file_clicked(self) -> None:
        file_address_name = "C:/Users/lsy/Desktop/music.mp3"
        audio_format = "mp3"  # wav, mp3
        sample_rate = 480  # 320, 441, 480
        without_effects = True  # True, False
        rendered_track = "master"  # master, selected_tracks, all_individual_tracks
        export_range = "loop"  # whole_project, loop
        channels = "mono"  # mono, stereo
        audio_quality = 320  # wav(16, 24, 32) OR mp3(128, 192, 256, 320)

        self.automation.export_file(
            file_address_name,
            rendered_track,
            without_effects,
            export_range,
            channels,
            audio_format,
            sample_rate,
            audio_quality,
        )
