![Termonalisa Header](Assets/termonalisa_header.png)

<p align="center">
  <img src="https://img.shields.io/badge/python-3.6+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/github/stars/emrelive/termonalisa?style=social" alt="Stars">
</p>

<p align="center">
  Transform your images into ASCII art in the terminal.
</p>

## Quick Demo

![Termonalisa Preview](Assets/termonalisa_preview.gif)

## Installation

```bash
git clone https://github.com/emrelive/termonalisa.git
cd termonalisa
pip install .
```

This will automatically install all required dependencies (Pillow, colorama).

## Usage

After installation, run the program:

```bash
termonalisa
```

The program will guide you through the process:

1. **Enter image path**: Provide the path to your image file (or drag and drop)
2. **Select mode**: Choose between Normal Mode or All Combinations
3. **Configure settings** (Normal Mode):
   - Character set (standard, detailed, minimal, blocks, binary, dots, shades)
   - Edge detection (on/off)
   - Inverse mode (on/off)
   - Color mode (none, basic, 256 colors, truecolor)
4. **Save output**: Export as TXT, SVG, or PNG

## Supported Formats

- Images: JPG, JPEG, PNG, BMP, WEBP
- Animated: GIF

## Modes

### Normal Mode
Customize your ASCII art with individual settings.

### All Combinations Mode
Automatically generates all possible combinations with different character sets, colors, and effects.

<table>
  <tr>
    <td><img src="Assets/example_outputs/1.png" width="400"/></td>
    <td><img src="Assets/example_outputs/2.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/3.png" width="400"/></td>
    <td><img src="Assets/example_outputs/4.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/5.png" width="400"/></td>
    <td><img src="Assets/example_outputs/6.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/7.png" width="400"/></td>
    <td><img src="Assets/example_outputs/8.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/9.png" width="400"/></td>
    <td><img src="Assets/example_outputs/10.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/11.png" width="400"/></td>
    <td><img src="Assets/example_outputs/12.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/13.png" width="400"/></td>
    <td><img src="Assets/example_outputs/14.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="Assets/example_outputs/15.png" width="400"/></td>
    <td><img src="Assets/example_outputs/16.png" width="400"/></td>
  </tr>
</table>

## Requirements

- Python 3.6+
- Pillow (auto-installed)
- colorama (auto-installed)

## Troubleshooting

**Colors not showing properly?**
- Use a modern terminal emulator (Windows Terminal, iTerm2, GNOME Terminal, VS Code Terminal)
- Some terminals may not support TrueColor mode

**Installation fails?**
- Update pip first: `pip install --upgrade pip`
- Try with Python 3.8+: `python3.8 -m pip install .`

**Permission denied error?**
- Use `pip install --user .` instead
- Or install in a virtual environment

## Contributing

Contributions are welcome! Feel free to:
- Report bugs by opening an issue
- Suggest new features
- Submit pull requests
- Improve documentation

## License

MIT License - see [LICENSE](LICENSE) file for details.

---

<p align="center">
  <b>Created by Emre Maras in Samsun/Atakum, October 2025</b>
</p>

<p align="center">
  ⭐ If you like it, don't forget to star the repo!
</p>
