"""
User Settings Manager

A simple Python project to manage user settings using a dictionary.
Supports:
- Add setting
- Update setting
- Delete setting
- View settings
"""


def add_setting(settings: dict, setting_tuple: tuple) -> str:
    """
    Add a new setting to the dictionary.
    """
    key, value = setting_tuple
    key = key.lower()
    value = value.lower()

    if key in settings:
        return (
            f"Setting '{key}' already exists! "
            "Cannot add a new setting with this name."
        )

    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(settings: dict, setting_tuple: tuple) -> str:
    """
    Update an existing setting.
    """
    key, value = setting_tuple
    key = key.lower()
    value = value.lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"

    return (
        f"Setting '{key}' does not exist! "
        "Cannot update a non-existing setting."
    )


def delete_setting(settings: dict, key: str) -> str:
    """
    Delete a setting from the dictionary.
    """
    key = key.lower()

    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"

    return "Setting not found!"


def view_settings(settings: dict) -> str:
    """
    Display all current settings.
    """
    if not settings:
        return "No settings available."

    output = "Current User Settings:\n"

    for key, value in settings.items():
        output += f"- {key.capitalize()}: {value}\n"

    return output


if __name__ == "__main__":
    # Sample settings dictionary
    test_settings = {
        "theme": "dark",
        "language": "english",
        "notifications": "enabled",
    }

    print(view_settings(test_settings))

    print(add_setting(test_settings, ("Font", "Arial")))
    print(update_setting(test_settings, ("Theme", "Light")))
    print(delete_setting(test_settings, "Language"))

    print("\nUpdated Settings:\n")
    print(view_settings(test_settings))