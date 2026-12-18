"""Application color palette and theme management.

This module defines the color scheme used throughout the ActiveWallpaper
application. Colors are stored in hex format and can be easily modified
to change the application's appearance.

The color palette includes:
- Primary/Secondary/Tertiary colors for the main theme
- Success/Danger/Warning colors for status indicators
- Light/Dark colors for backgrounds and text
- Highlight and hover colors for interactive elements

Attributes:
    appColors (AppColors): Global instance of the color palette.

Example:
    Access colors throughout the application::

        from core.app_colors import appColors

        color = appColors.primary_rbg  # "#07293E"
        from PySide6.QtGui import QColor
        q_color = QColor(appColors.dark_rbg)
"""


class AppColors:
    """Color palette for the ActiveWallpaper application.

    This class defines all colors used in the UI and graphics. Colors are
    stored as hex strings (RGB format) for compatibility with both Qt and
    OpenGL.

    Attributes:
        white_rgb (str): White color (#ffffff).
        black_rgb (str): Black color (#000000).
        primary_rbg (str): Primary theme color (#07293E - dark blue).
        primary_tint_rbg (str): Tinted version of primary.
        primary_shade_rbg (str): Shaded version of primary.
        secondary_rbg (str): Secondary theme color (#2587B2 - light blue).
        secondary_tint_rbg (str): Tinted version of secondary.
        secondary_shade_rbg (str): Shaded version of secondary.
        tertiary_rbg (str): Tertiary theme color (#0D7AA9).
        tertiary_tint_rbg (str): Tinted version of tertiary.
        tertiary_shade_rbg (str): Shaded version of tertiary.
        success_rbg (str): Success indicator color (green #1D971B).
        success_tint_rbg (str): Tinted version of success.
        success_shade_rbg (str): Shaded version of success.
        danger_rbg (str): Danger/error indicator color (red #EB445A).
        danger_tint_rbg (str): Tinted version of danger.
        danger_shade_rbg (str): Shaded version of danger.
        warning_rbg (str): Warning indicator color (orange #EA9E0B).
        warning_tint_rbg (str): Tinted version of warning.
        warning_shade_rbg (str): Shaded version of warning.
        medium_rbg (str): Medium gray color (#92949c).
        medium_tint_rbg (str): Tinted version of medium.
        medium_shade_rbg (str): Shaded version of medium.
        light_rbg (str): Light color (#f4f5f8).
        light_tint_rbg (str): Tinted version of light.
        light_shade_rbg (str): Shaded version of light.
        dark_rbg (str): Dark color (#222428).
        dark_tint_rbg (str): Tinted version of dark.
        dark_shade_rbg (str): Shaded version of dark.
        hover_rbg (str): Hover state color (#DFF6FF).
        hover_tint_rbg (str): Tinted version of hover.
        hover_shade_rbg (str): Shaded version of hover.
        highlight_rbg (str): Highlight color (#55A0D6).
        highlight_tint_rbg (str): Tinted version of highlight.
        highlight_shade_rbg (str): Shaded version of highlight.
        color_keys (dict): Dictionary mapping color names to hex values.

    Note:
        All RGB values are stored as hex strings for compatibility with
        both Qt's QColor and OpenGL's color specifications.

    Example:
        Use colors in the application::

            from core.app_colors import appColors
            from PySide6.QtGui import QColor

            # Create Qt color
            bg_color = QColor(appColors.dark_rbg)

            # Use in OpenGL
            r = int(appColors.primary_rbg[1:3], 16) / 255.0
            g = int(appColors.primary_rbg[3:5], 16) / 255.0
            b = int(appColors.primary_rbg[5:7], 16) / 255.0
    """
    white_rgb = "#ffffff"
    black_rgb = "#000000"

    primary_rbg = "#07293E"
    primary_tint_rbg = "#203e51"
    primary_shade_rbg = "#062437"

    secondary_rbg = "#2587B2"
    secondary_tint_rbg = "#3B93BA"
    secondary_shade_rbg = "#21779D"

    tertiary_rbg = "#0D7AA9"
    tertiary_tint_rbg = "#2587B2"
    tertiary_shade_rbg = "#2587B2"

    success_rbg = "#1D971B"
    success_tint_rbg = "#35A132"
    success_shade_rbg = "#1A8518"

    danger_rbg = "#EB445A"
    danger_tint_rbg = "#ED576B"
    danger_shade_rbg = "#cf3c4f"

    warning_rbg = "#EA9E0B"
    warning_tint_rbg = "#ffca22"
    warning_shade_rbg = "#e0ac08"

    medium_rbg = "#92949c"
    medium_tint_rbg = "#9d9fa6"
    medium_shade_rbg = "#808289"

    light_rbg = "#f4f5f8"
    light_tint_rbg = "#f5f6f9"
    light_shade_rbg = "#d7d8da"

    dark_rbg = "#222428"
    dark_tint_rbg = "#383a3e"
    dark_shade_rbg = "#1e2023"

    hover_rbg = "#DFF6FF"
    hover_tint_rbg = "#C4D8E0"
    hover_shade_rbg = "#E2F7FF"

    highlight_rbg = "#55A0D6"
    highlight_tint_rbg = "#4B8DBC"
    highlight_shade_rbg = "#66AADA"

    color_keys = {
        "white_rbg": "#ffffff",
        "black_rbg": "#000000",

        "primary_rbg": "#07293E",
        "primary_tint_rbg": "#203e51",
        "primary_shade_rbg": "#062437",

        "secondary_rbg": "#2587B2",
        "secondary_tint_rbg": "#3B93BA",
        "secondary_shade_rbg": "#21779D",

        "tertiary_rbg": "#0D7AA9",
        "tertiary_tint_rbg": "#2587B2",
        "tertiary_shade_rbg": "#2587B2",

        "success_rbg": "#1D971B",
        "success_tint_rbg": "#35A132",
        "success_shade_rbg": "#1A8518",

        "danger_rbg": "#EB445A",
        "danger_tint_rbg": "#ED576B",
        "danger_shade_rbg": "#cf3c4f",

        "warning_rbg": "#EA9E0B",
        "warning_tint_rbg": "#ffca22",
        "warning_shade_rbg": "#e0ac08",

        "medium_rbg": "#92949c",
        "medium_tint_rbg": "#9d9fa6",
        "medium_shade_rbg": "#808289",

        "light_rbg": "#f4f5f8",
        "light_tint_rbg": "#f5f6f9",
        "light_shade_rbg": "#d7d8da",

        "dark_rbg": "#222428",
        "dark_tint_rbg": "#383a3e",
        "dark_shade_rbg": "#1e2023",

        "hover_rbg": "#DFF6FF",
        "hover_tint_rbg": "#C4D8E0",
        "hover_shade_rbg": "#E2F7FF",

        "highlight_rbg": "#55A0D6",
        "highlight_tint_rbg": "#4B8DBC",
        "highlight_shade_rbg": "#66AADA",
    }

appColors = AppColors()