# hex-color-to-color-name (Python)

Converts hex codes to color names. Python port of the
[TypeScript package](https://github.com/jeff3754/HexColorToColorName).

```python
from hex_color_to_color_name import get_color_name, get_color_packet

get_color_name("#1E90FF")  # "Dodger Blue"
get_color_name("F00")  # "Red"
get_color_packet("#1E90F0")  # ColorPacket(color_name='Dodger Blue',
#   hex_code='1E90F0', rgb=(30, 144, 240),
#   hsl=(207, 88, 53))
```

Accepts 3-, 4- (alpha ignored) and 6-digit hex, with or without `#`.
Invalid input returns `"Invalid Color: <code>"`, matching the TypeScript
package.
