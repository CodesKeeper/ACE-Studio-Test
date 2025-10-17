def share_proj(model_qt) -> None:
    """
    Share project.
    Args:
        model_qt: UI model object of Qt

    Returns:
        None
    """

    # Click the share button in the upper right corner
    model_qt.getLabel("share_btn").click(2, 17)

    # Click the bottommost share button on the pop-up window
    model_qt.getButton("confirm_share").click()