"""All 47 cases from src/__tests__/color-name.test.ts, ported 1:1."""

import pytest

from hex_color_to_color_name import get_color_name, get_color_packet

NAME_CASES = [
    # valid 6-digit
    ("#000000", "Black"),
    ("#FF0000", "Red"),
    ("#00FF00", "Green"),
    ("#0000FF", "Blue"),
    ("#FFFFFF", "White"),
    # valid 3-digit
    ("#000", "Black"),
    ("#F00", "Red"),
    ("#0F0", "Green"),
    ("#00F", "Blue"),
    ("#FFF", "White"),
    # without # prefix
    ("000000", "Black"),
    ("FF0000", "Red"),
    ("000", "Black"),
    ("F00", "Red"),
    # valid 4-digit, alpha ignored
    ("#F00F", "Red"),
    ("000F", "Black"),
    ("#0F0F", "Green"),
    ("FFFF", "White"),
    # invalid
    ("12345", "Invalid Color: 12345"),
    ("#GGHHII", "Invalid Color: #GGHHII"),
    ("#1234567", "Invalid Color: #1234567"),
    ("#12", "Invalid Color: #12"),
    ("#", "Invalid Color: #"),
    ("", "Invalid Color: "),
    # specific known color
    ("#1E90FF", "Dodger Blue"),
    # closest matches
    ("#FF0101", "Red"),
    ("#01FF01", "Green"),
    ("#0101FF", "Blue"),
    ("#1E90F0", "Dodger Blue"),
    ("#FAFAFA", "Alabaster"),
    ("#050505", "Black"),
]

# (code, color_name, hex_code, rgb, hsl)
PACKET_CASES = [
    ("#000000", "Black", "000000", (0, 0, 0), (0, 0, 0)),
    ("#F00", "Red", "FF0000", (255, 0, 0), (0, 100, 50)),
    ("000000", "Black", "000000", (0, 0, 0), (0, 0, 0)),
    ("F00", "Red", "FF0000", (255, 0, 0), (0, 100, 50)),
    ("#F00F", "Red", "FF0000", (255, 0, 0), (0, 100, 50)),
    ("000F", "Black", "000000", (0, 0, 0), (0, 0, 0)),
    ("#FF0101", "Red", "FF0101", (255, 1, 1), (0, 100, 50)),
    ("#01FF01", "Green", "01FF01", (1, 255, 1), (120, 100, 50)),
    ("#0101FF", "Blue", "0101FF", (1, 1, 255), (240, 100, 50)),
    ("#1E90F0", "Dodger Blue", "1E90F0", (30, 144, 240), (207, 88, 53)),
    ("12345", "Invalid Color: 12345", "12345", (0, 0, 0), (0, 0, 0)),
    ("#GGHHII", "Invalid Color: #GGHHII", "#GGHHII", (0, 0, 0), (0, 0, 0)),
    ("#1234567", "Invalid Color: #1234567", "#1234567", (0, 0, 0), (0, 0, 0)),
    ("#12", "Invalid Color: #12", "#12", (0, 0, 0), (0, 0, 0)),
    ("#", "Invalid Color: #", "#", (0, 0, 0), (0, 0, 0)),
    ("", "Invalid Color: ", "", (0, 0, 0), (0, 0, 0)),
]


@pytest.mark.parametrize(("code", "expected"), NAME_CASES)
def test_get_color_name(code, expected):
    assert get_color_name(code) == expected


@pytest.mark.parametrize(("code", "name", "hex_code", "rgb", "hsl"), PACKET_CASES)
def test_get_color_packet(code, name, hex_code, rgb, hsl):
    packet = get_color_packet(code)
    assert packet.color_name == name
    assert packet.hex_code == hex_code
    assert packet.rgb == rgb
    assert packet.hsl == hsl
