from leanproAuto import QtAuto, WinAuto


class AutomationManager:
    def __init__(self, model_qt=None, model_win=None) -> None:
        self.model_qt = model_qt
        self.model_win = model_win

    def initialize_models(self, model_path) -> "AutomationManager":
        """initialize models"""
        if not self.model_qt:
            self.model_qt = QtAuto.loadModel(model_path)
        if not self.model_win:
            self.model_win = WinAuto.loadModel(model_path)
        return self

    def new_proj(self) -> None:
        """new project"""
        from src.core.operations.file_ops import new_proj
        new_proj(self.model_qt)

    def open_proj(self, file_address_name) -> None:
        """open project"""
        from src.core.operations.file_ops import open_proj
        open_proj(self.model_qt, self.model_win, file_address_name)

    def save_proj(self, file_address_name) -> None:
        """save project"""
        from src.core.operations.file_ops import save_proj
        save_proj(self.model_qt, self.model_win, file_address_name)

    def save_as_proj(self, file_address_name) -> None:
        """save as project"""
        from src.core.operations.file_ops import save_as_proj
        save_as_proj(self.model_qt, self.model_win, file_address_name)

    def collect_save_proj(self, file_address_name) -> None:
        """collect and save project"""
        from src.core.operations.file_ops import collect_save_proj
        collect_save_proj(self.model_qt, self.model_win, file_address_name)

    def export_file(
            self,
            file_address_name,
            rendered_track,
            without_effects,
            export_range,
            channels,
            audio_format,
            sample_rate,
            audio_quality
    ) -> None:
        """export file"""
        from src.core.operations.export_ops import export_file
        export_file(
            self.model_qt,
            self.model_win,
            file_address_name,
            rendered_track,
            without_effects,
            export_range,
            channels,
            audio_format,
            sample_rate,
            audio_quality,
        )
