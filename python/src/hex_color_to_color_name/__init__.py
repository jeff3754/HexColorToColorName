"""Converts hex codes to color names.

Python port of the TypeScript package ``hex-color-to-color-name``
(https://github.com/jeff3754/HexColorToColorName). Behaviour matches the
TypeScript implementation, including its invalid-input message and its
``Math.round`` rounding in HSL conversion.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass

from ._color_names import COLOR_NAMES

__all__ = ["ColorPacket", "get_color_name", "get_color_packet"]
__version__ = "2.0.10"

_HEX_RE = re.compile(r"^(?:[0-9A-F]{3}|[0-9A-F]{4}|[0-9A-F]{6})$")


@dataclass(frozen=True)
class ColorPacket:
    color_name: str
    hex_code: str
    rgb: tuple[int, int, int]
    hsl: tuple[int, int, int]


def _js_round(value: float) -> int:
    """Match JavaScript ``Math.round`` (half up), not Python banker's rounding."""
    return math.floor(value + 0.5)


def _rgb(hex_color: str) -> tuple[int, int, int]:
    return (
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16),
    )


def _hsl(hex_color: str) -> tuple[int, int, int]:
    r, g, b = (channel / 255 for channel in _rgb(hex_color))
    max_channel = max(r, g, b)
    min_channel = min(r, g, b)
    lightness = (max_channel + min_channel) / 2
    if max_channel == min_channel:
        hue = saturation = 0.0
    else:
        delta = max_channel - min_channel
        saturation = (
            delta / (2 - max_channel - min_channel)
            if lightness > 0.5
            else delta / (max_channel + min_channel)
        )
        if max_channel == r:
            hue = (g - b) / delta + (6 if g < b else 0)
        elif max_channel == g:
            hue = (b - r) / delta + 2
        else:
            hue = (r - g) / delta + 4
        hue /= 6
    return (
        _js_round(hue * 360),
        _js_round(saturation * 100),
        _js_round(lightness * 100),
    )


def _process_hex(color: str) -> str | None:
    hex_code = color.strip().removeprefix("#").upper()
    if not _HEX_RE.match(hex_code):
        return None
    if len(hex_code) in (3, 4):  # 4-digit form: alpha digit is discarded
        r, g, b = hex_code[0], hex_code[1], hex_code[2]
        hex_code = f"{r}{r}{g}{g}{b}{b}"
    return hex_code


_PROCESSED = tuple(
    (name, _rgb(hex_code), _hsl(hex_code)) for hex_code, name in COLOR_NAMES.items()
)


def _find_color_name(processed_hex: str) -> str:
    exact = COLOR_NAMES.get(processed_hex)
    if exact is not None:
        return exact
    r, g, b = _rgb(processed_hex)
    h, s, lightness = _hsl(processed_hex)
    best_distance: int | None = None
    closest = f"Closest Match for #{processed_hex}"
    for name, (er, eg, eb), (eh, es, el) in _PROCESSED:
        rgb_distance = (r - er) ** 2 + (g - eg) ** 2 + (b - eb) ** 2
        hsl_distance = (h - eh) ** 2 + (s - es) ** 2 + (lightness - el) ** 2
        total = rgb_distance + hsl_distance * 2
        if best_distance is None or total < best_distance:
            best_distance = total
            closest = name
    return closest


def get_color_name(code: str) -> str:
    """Return the closest human-readable color name for a hex code.

    Accepts 3-, 4- (alpha ignored) and 6-digit hex, with or without ``#``.
    Invalid input returns ``"Invalid Color: <code>"``, matching the
    TypeScript package.
    """
    processed = _process_hex(code)
    if processed is None:
        return f"Invalid Color: {code}"
    return _find_color_name(processed)


def get_color_packet(code: str) -> ColorPacket:
    """Return name, normalized hex, RGB and HSL for a hex code."""
    processed = _process_hex(code)
    if processed is None:
        return ColorPacket(f"Invalid Color: {code}", code, (0, 0, 0), (0, 0, 0))
    return ColorPacket(
        _find_color_name(processed), processed, _rgb(processed), _hsl(processed)
    )
