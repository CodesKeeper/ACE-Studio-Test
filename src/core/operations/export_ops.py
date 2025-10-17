import os
import time


def current_rendered_track_label(model_qt, rendered_track) -> bool:
    """
    Choose the track to be rendered.
    Args:
        model_qt: UI model object
        rendered_track(str): the track to be rendered, options are "master", "selected_tracks", "all_individual_tracks"

    Returns:
        bool: True if successful, False otherwise

    """

    try:
        track_coords = {
            "master": 60,
            "selected_tracks": 95,
            "all_individual_tracks": 130
        }

        timeout = 10
        start_time = time.perf_counter()
        check_interval = 0.1

        # wait for the Export Page to appear
        while not model_qt.getWindow("ExportAudioConfigDialog").exists():
            elapsed_time = time.perf_counter() - start_time
            if elapsed_time >= timeout:
                print(f"Timeout: The Export Page did not appear within {timeout} seconds.")
                return False
            time.sleep(check_interval)

        # determine which option is currently selected
        current_track = next(p for p in track_coords if model_qt.getPattern(p).exists())
        if current_track != rendered_track:
            model_qt.getPattern(current_track).click()
            model_qt.getLabel("exportRenderedTrackLabel").click(230, track_coords[rendered_track])

        return True

    except Exception as e:
        print(f"Rendered track setting error: {e}")
        return False


def without_effects_check(model_qt, without_effects) -> bool:
    """
    Choose whether to export without effects.
    Args:
        model_qt: UI model object
        without_effects(bool): whether to export without effects, options are True, False

    Returns:
        bool: True if successful, False otherwise

    """
    try:
        if model_qt.getPattern("without_effects_check").exists() and without_effects != True:
            model_qt.getCheckBox("withoutEffectsCheckBox").click()

        elif not model_qt.getPattern("without_effects_check").exists() and without_effects != False:
            model_qt.getCheckBox("withoutEffectsCheckBox").click()
        return True
    except Exception as e:
        print(f"Export Without effects setting error: {e}")
        return False


def current_export_range_label(model_qt, export_range) -> bool:
    """
    Choose the range of audio to be exported.
    Args:
        model_qt: UI model object
        export_range(str): the range to be exported, options are "whole_project", "loop"

    Returns:
        bool: True if successful, False otherwise

    """
    try:
        if model_qt.getPattern("whole_projects").exists() and export_range != "whole_project":
            model_qt.getPattern("whole_projects").click()
            # choose Loop
            model_qt.getLabel("exportRangeLabel").click(230, 95)

        elif model_qt.getPattern("clip_loop").exists() and export_range != "loop":
            model_qt.getPattern("clip_loop").click()
            # choose Whole Project
            model_qt.getLabel("exportRangeLabel").click(230, 60)
        return True
    except Exception as e:
        print(f"Export Range setting error: {e}")
        return False


def current_channels_label(model_qt, channels) -> bool:
    """
    Choose the channels of audio file to be exported.
    Args:
        model_qt: UI model object
        channels(str): the channels to be exported, options are "mono", "stereo"

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if model_qt.getPattern("mono").exists() and channels != "mono":
            model_qt.getPattern("mono").click()
            # choose stereo
            model_qt.getLabel("exportChannelLabel").click(175, 95)
        elif model_qt.getPattern("stereo").exists() and channels != "stereo":
            model_qt.getPattern("stereo").click()
            # choose mono
            model_qt.getLabel("exportChannelLabel").click(175, 60)

        return True
    except Exception as e:
        print(f"Channels setting error: {e}")
        return False


def current_audio_format_label(model_qt, audio_format) -> bool:
    """
    Choose the format of audio file to be exported.

    Args:
        model_qt: UI model object
        audio_format(str): the format to be exported, options are "wav", "mp3"

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if model_qt.getPattern("audio_wav").exists() and audio_format != "wav":
            model_qt.getPattern("audio_wav").click()
            # choose mp3
            model_qt.getLabel("exportFormatLabel").click(175, 95)

        elif model_qt.getPattern("audio_mp3").exists() and audio_format != "mp3":
            model_qt.getPattern("audio_mp3").click()
            # choose wav
            model_qt.getLabel("exportFormatLabel").click(175, 60)

        return True
    except Exception as e:
        print(f"Format setting error: {e}")
        return False


def current_sample_rate_label(model_qt, sample_rate) -> bool:
    """
    Choose the sample rate of audio file to be exported.
    Args:
        model_qt: UI model object
        sample_rate(int): the sample rate to be exported, options are 320, 441, 480

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        configs = {
            320: ["hz_320", 60],
            441: ["hz_441", 95],
            480: ["hz_480", 130]
        }

        current_sample_rate = next(p for p in configs if model_qt.getPattern(configs[p][0]).exists())

        if current_sample_rate != sample_rate:
            model_qt.getPattern(configs[current_sample_rate][0]).click()
            model_qt.getLabel("exportSampleRateLabel").click(175, configs[sample_rate][1])
        return True

    except Exception as e:
        print(f"Sample Rate setting error: {e}")
        return False


def current_bit_depth_rate_label(model_qt, audio_format, bit_depth, bit_rate) -> bool:
    """
    Choose the bit depth or bit rate of audio file to be exported.
    Args:
        model_qt: UI model object
        audio_format: the format to be exported, options are "wav", "mp3"
        bit_depth: the bit depth to be exported when audio_format is "wav", options are 16, 24, 32
        bit_rate: the bit rate to be exported when audio_format is "mp3", options are 128, 192, 256, 320
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if audio_format == "mp3":
            # MP3 bit rate configuration
            configs = {
                128: ["kbps_128", 60],
                192: ["kbps_192", 95],
                256: ["kbps_256", 130],
                320: ["kbps_320", 160]
            }
            label_name = "exportBitRateLabel"
            target_value = bit_rate

        elif audio_format == "wav":
            # WAV bit depth configuration
            configs = {
                16: ["bit_16", 60],
                24: ["bit_24", 95],
                32: ["bit_32", 130]
            }
            label_name = "exportBitDepthLabel"
            target_value = bit_depth

        else:
            return False

        current_value = next(p for p in configs if model_qt.getPattern(configs[p][0]).exists())

        if current_value != target_value:
            model_qt.getPattern(configs[current_value][0]).click()
            model_qt.getLabel(label_name).click(175, configs[target_value][1])

        return True
    except Exception as e:
        print(f"Bit Depth/Rate setting error: {e}")
        return False


def audio_format_depth_or_rate(audio_format, bit_depth, bit_rate) -> None:
    """
    Check whether the audio format, the bit depth and the bit rate are all compatible.
    Args:
        audio_format: the format to be exported, options are "wav", "mp3"
        bit_depth(int): the bit depth of the "wav" format, options are 16, 24, 32
        bit_rate(int): the bit rate of the "mp3" format, options are 128, 192, 256, 320

    Returns:
        None
    """
    if audio_format not in ("wav", "mp3"):
        raise ValueError("the value of audio_format must be either 'wav' or 'mp3'.")

    if bit_depth is not None and bit_depth not in {16, 24, 32}:
        raise ValueError("The value of wav's bit_depth must be one of 16, 24, or 32.")
    if bit_rate is not None and bit_rate not in {128, 192, 256, 320}:
        raise ValueError("The value of mp3's bit_rate must be one of 128, 192, 256, 320 or 480.")


def export_file(
        model_qt,
        model_win,
        file_address_name,
        rendered_track,
        without_effects,
        export_range,
        channels,
        audio_format,
        sample_rate,
        audio_quality
) -> None:
    """
    Export file.

    Args:
        model_qt: UI model object of Qt
        model_win: UI model object of Windows
        file_address_name(str): the storage location and name of the project
        rendered_track(str): the track to be rendered, options are "selected_tracks", "master", "all_individual_tracks"
        without_effects(bool): whether to export without effects, options are True, False
        export_range(str): the range to be exported, options are "whole_project", "loop"
        channels(str): the channels to be exported, options are "mono", "stereo"
        audio_format(str): the format to be exported, options are "wav", "mp3"
        sample_rate(int): the sample rate to be exported, options are 320, 441, 480
        audio_quality(int): the audio quality to be exported, options are (wav)16, 24, 32 OR (mp3)128, 192, 256, 320

    Returns:
        None
    """
    if audio_format == "wav":
        bit_depth = audio_quality
        bit_rate = None
    else:
        bit_rate = audio_quality
        bit_depth = None

    audio_format_depth_or_rate(audio_format, bit_depth, bit_rate)

    # Click "export_btn"
    model_qt.getLabel("export_btn").click(17, 8)

    # Set options
    options = [
        current_rendered_track_label(model_qt, rendered_track),
        without_effects_check(model_qt, without_effects),
        current_export_range_label(model_qt, export_range),
        current_channels_label(model_qt, channels),
        current_audio_format_label(model_qt, audio_format),
        current_sample_rate_label(model_qt, sample_rate),
        current_bit_depth_rate_label(model_qt, audio_format, bit_depth, bit_rate)
    ]
    # Check whether each parameter is set correctly
    if all(options):
        # Click "export_confirm"
        model_qt.getButton("export_confirm").click()
    else:
        raise Exception("Parameter setting error. Please check.")

    # Click "export_file_name"
    model_win.getEdit("export_file_name").click(187, 8)

    # Set value
    model_win.getEdit("export_file_name").set(os.path.normpath(file_address_name))

    # Click "export_save"
    model_win.getButton("export_save").click()
    if model_win.getWindow("confirm_save_as").exists() and model_win.getButton("confirm_save_as_yes").exists():
        model_win.getButton("confirm_save_as_yes").click()
