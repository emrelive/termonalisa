#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
import subprocess
import platform
import time

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False

VERSION = "v1"
GITHUB_URL = "github.com/emrelive/termonalisa"

ASCII_CHARS_SETS = {
    'standard': "@B%8&#WM$oahkbdpqwmZO0QLI;:,. ",
    'detailed': "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
    'minimal': " .:-=+*#%@",
    'blocks': " ░▒▓█",
    'binary': " 01",
    'dots': " .·:∴∷⁖⁘⁙",
    'shades': " ▱▰▪▫■□▢▣▤▥▦▧▨▩",
}

ASCII_CHARS = ASCII_CHARS_SETS['standard']

def print_header():
    width = 85
    logo = [
"                                                                ▄▄▄▄▄▄          ",
"▄▄▄▄▄▄▄ ▄▄▄▄▄▄ ▄▄▄▄▄  ▄▄   ▄▄  ▄▄▄▄▄  ▄▄   ▄  ▄▄▄▄▄  ▄      ▄ ▄▀ ▄▄▄▄ ▀▄  ▄▄▄▄▄ ",
"   █    █      █    █ █ ▀▄▀ █ █▀   ▀█ █ ▀▄ █ █     █ █      █ █ ▀▄   █ █ █     █",
"   █    █▀▀▀   █▀▀▀▀▄ █  █  █ █     █ █  ▀▄█ █▀▀▀▀▀█ █      █ █ ▄ ▀▀▄  █ █▀▀▀▀▀█",
"   █    █▄▄▄▄▄ █    █ █     █ ▀█▄▄▄█▀ █    █ █     █ █▄▄▄▄▄ █ █ ▀▄▄▄▄▀ █ █     █",
"                                                               ▀▄▄▄▄▄▄▀         "
    ]

    s_positions = [
        [(64, 72)],
        [(62, 74)],
        [(62, 73)],
        [(62, 73)],
        [(62, 73)],
        [(63, 72)]
    ]

    def get_gradient_color(row, col, total_rows=6, total_cols=10):
        progress = (row + col) / (total_rows + total_cols - 2)
        r = int(100 + (255 - 100) * progress)
        g = int(200 - (200 - 180) * progress)
        b = int(255 - (255 - 240) * progress)
        return f"\033[38;2;{r};{g};{b}m"

    info_line = f"{VERSION}  •  {GITHUB_URL}"

    if COLORAMA_AVAILABLE:
        print(f"\n{Fore.CYAN}╭{'─' * (width - 2)}╮{Style.RESET_ALL}")
        for idx, line in enumerate(logo):
            centered_line = line.center(width - 2)
            colored_line = ""

            for i, char in enumerate(centered_line):
                is_s_char = False
                for start, end in s_positions[idx]:
                    adjusted_start = start + (width - 2 - len(line)) // 2
                    adjusted_end = end + (width - 2 - len(line)) // 2
                    if adjusted_start <= i <= adjusted_end:
                        is_s_char = True
                        col_in_s = i - adjusted_start
                        color = get_gradient_color(idx, col_in_s)
                        colored_line += f"{color}{char}\033[0m"
                        break

                if not is_s_char:
                    colored_line += f"{Fore.BLUE}{Style.BRIGHT}{char}"

            print(f"{Fore.CYAN}│{colored_line}{Fore.CYAN}│{Style.RESET_ALL}")

        print(f"{Fore.CYAN}├{'─' * (width - 2)}┤{Style.RESET_ALL}")
        print(f"{Fore.CYAN}│{Fore.CYAN}{info_line.center(width - 2)}{Fore.CYAN}│{Style.RESET_ALL}")
        print(f"{Fore.CYAN}╰{'─' * (width - 2)}╯{Style.RESET_ALL}\n")
    else:
        print(f"\n╭{'─' * (width - 2)}╮")
        for line in logo:
            print(f"│{line.center(width - 2)}│")
        print(f"├{'─' * (width - 2)}┤")
        print(f"│{info_line.center(width - 2)}│")
        print(f"╰{'─' * (width - 2)}╯\n")

def check_python():
    version = sys.version_info
    if version.major >= 3 and version.minor >= 6:
        return True
    else:
        print("Python 3.6+ is required.")
        print("\nHow to install Python on Windows:")
        print("  1. Go to https://www.python.org/downloads/")
        print("  2. Click 'Download Python' button")
        print("  3. Run the downloaded installer")
        print("  4. Check the 'Add Python to PATH' checkbox!")
        print("  5. Click 'Install Now'")
        return False

def install_package(package_name):
    try:
        print(f"Installing {package_name}... (this might take a moment, hang tight!)")
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", package_name, "--quiet"
        ])
        print(f"{package_name} installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print(f"Failed to install {package_name}.")
        print(f"\nTry installing manually:")
        print(f"  pip install {package_name}")
        return False

def check_dependencies():
    missing_packages = []
    try:
        import PIL
    except ImportError:
        missing_packages.append("Pillow")

    if not COLORAMA_AVAILABLE:
        missing_packages.append("colorama")

    if missing_packages:
        print(f"\n Missing libraries: {', '.join(missing_packages)}")
        response = input("Want me to install them automatically? (y/n): ").lower()

        if response == 'y' or response == 'yes':
            for package in missing_packages:
                if not install_package(package):
                    return False
            print("\nAll libraries are ready!")
            print("Now you need to restart the program:")
            print(f"   python {os.path.basename(__file__)}")
            sys.exit(0)
        else:
            print("\nTo install libraries manually:")
            for package in missing_packages:
                print(f"  pip install {package}")
            return False

    return True

def resize_image(image, new_width=100):
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * 0.50)
    return image.resize((new_width, new_height))

def apply_edge_detection(image):
    try:
        from PIL import ImageFilter, ImageOps
    except ImportError:
        print("PIL ImageFilter could not be loaded!")
        return image

    gray_image = image.convert("L")
    edge_image = gray_image.filter(ImageFilter.FIND_EDGES)
    edge_image = ImageOps.invert(edge_image)

    from PIL import ImageEnhance
    enhancer = ImageEnhance.Contrast(edge_image)
    edge_image = enhancer.enhance(2.0)

    return edge_image

def grayscale_to_ascii(image, charset='standard', inverse=False):
    chars = ASCII_CHARS_SETS.get(charset, ASCII_CHARS_SETS['standard'])

    if inverse:
        chars = chars[::-1]

    pixels = image.getdata()
    ascii_str = ""

    for i, pixel in enumerate(pixels):
        ascii_str += chars[min(pixel * len(chars) // 256, len(chars) - 1)]
        if (i + 1) % image.width == 0:
            ascii_str += "\n"
    return ascii_str

def colored_to_ascii(image, color_mode='256', charset='standard', inverse=False):
    chars = ASCII_CHARS_SETS.get(charset, ASCII_CHARS_SETS['standard'])

    if inverse:
        chars = chars[::-1]

    pixels = image.getdata()
    ascii_str = ""

    for i, pixel in enumerate(pixels):
        if isinstance(pixel, int):
            r = g = b = pixel
        else:
            r, g, b = pixel[:3] if len(pixel) >= 3 else (pixel[0], pixel[0], pixel[0])

        brightness = int(0.299 * r + 0.587 * g + 0.114 * b)
        char = chars[min(brightness * len(chars) // 256, len(chars) - 1)]

        if color_mode == 'truecolor':
            ascii_str += f"\033[38;2;{r};{g};{b}m{char}\033[0m"
        elif color_mode == '256':
            color_code = 16 + (36 * (r // 51)) + (6 * (g // 51)) + (b // 51)
            ascii_str += f"\033[38;5;{color_code}m{char}\033[0m"
        elif color_mode == 'basic':
            if brightness < 64:
                color = 30
            elif r > g and r > b:
                color = 31
            elif g > r and g > b:
                color = 32
            elif b > r and b > g:
                color = 34
            elif r > 128 and g > 128:
                color = 33
            elif r > 128 and b > 128:
                color = 35
            elif g > 128 and b > 128:
                color = 36
            else:
                color = 37
            ascii_str += f"\033[{color}m{char}\033[0m"
        else:
            ascii_str += char

        if (i + 1) % image.width == 0:
            ascii_str += "\n"

    return ascii_str

def image_to_ascii(image_path, width=100, color_mode='none', charset='standard', inverse=False, edge_mode=False):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow library could not be loaded!")
        return None

    try:
        image = Image.open(image_path)
        print(f"Image loaded: {image.size[0]}x{image.size[1]} pixels")
        image = resize_image(image, width)
        print(f"Resized to: {image.size[0]}x{image.size[1]}")

        if edge_mode:
            print("Applying edge detection...")
            image = apply_edge_detection(image)
            image = image.convert("L")
            ascii_art = grayscale_to_ascii(image, charset, inverse)
        elif color_mode != 'none':
            image = image.convert("RGB")
            ascii_art = colored_to_ascii(image, color_mode, charset, inverse)
        else:
            image = image.convert("L")
            ascii_art = grayscale_to_ascii(image, charset, inverse)

        return ascii_art

    except FileNotFoundError:
        print(f"File not found: {image_path}")
        print("Check the file path and try again!")
        return None
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return None

def get_charset():
    if COLORAMA_AVAILABLE:
        print(f"\n{Fore.CYAN}ASCII Character Set Selection{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}────────────────────────────────────────{Style.RESET_ALL}")
    else:
        print("\nASCII Character Set Selection")
        print("────────────────────────────────────────")

    print("  1. Standard (balanced detail)")
    print("  2. Detailed (maximum detail, 70 chars)")
    print("  3. Minimal (simple, clean)")
    print("  4. Blocks (unicode block characters)")
    print("  5. Binary (0s and 1s only)")
    print("  6. Dots (dotted pattern)")
    print("  7. Shades (unicode shade blocks)")

    while True:
        choice = input("\nSelect character set (1-7): ").strip()

        if choice == '1':
            return 'standard'
        elif choice == '2':
            return 'detailed'
        elif choice == '3':
            return 'minimal'
        elif choice == '4':
            return 'blocks'
        elif choice == '5':
            return 'binary'
        elif choice == '6':
            return 'dots'
        elif choice == '7':
            return 'shades'
        else:
            print("Invalid choice! Please enter 1-7.")
            continue

def get_edge_mode():
    if COLORAMA_AVAILABLE:
        print(f"\n{Fore.CYAN}Edge Detection Mode{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}───────────────────────────────{Style.RESET_ALL}")
    else:
        print("\nEdge Detection Mode")
        print("───────────────────────────────")

    print("  Edge detection mode extracts and highlights edges/outlines.")
    print("  Creates a sketch-like effect showing only contours.")

    while True:
        choice = input("\nEnable edge detection? (y/n): ").strip().lower()

        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Invalid choice! Please enter y or n.")
            continue

def get_inverse_mode():
    if COLORAMA_AVAILABLE:
        print(f"\n{Fore.CYAN}Inverse Mode{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}───────────────────────────────{Style.RESET_ALL}")
    else:
        print("\nInverse Mode")
        print("───────────────────────────────")

    print("  Inverse mode reverses the character brightness mapping.")
    print("  Dark areas become light and vice versa.")

    while True:
        choice = input("\nEnable inverse mode? (y/n): ").strip().lower()

        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Invalid choice! Please enter y or n.")
            continue

def get_color_mode():
    if COLORAMA_AVAILABLE:
        print(f"\n{Fore.CYAN}Color Mode Selection{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}───────────────────────────────{Style.RESET_ALL}")
    else:
        print("\nColor Mode Selection")
        print("───────────────────────────────")

    print("  1. None (Classic grayscale ASCII)")
    print("  2. Basic (16 colors)")
    print("  3. 256 colors (recommended)")
    print("  4. TrueColor (24-bit RGB)")

    while True:
        choice = input("\nSelect color mode (1-4): ").strip()

        if choice == '1':
            return 'none'
        elif choice == '2':
            return 'basic'
        elif choice == '3':
            return '256'
        elif choice == '4':
            return 'truecolor'
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")
            continue

def print_progress_bar(current, total, bar_length=50, prefix='Progress'):
    filled_length = int(bar_length * current // total)
    bar = '█' * filled_length + '░' * (bar_length - filled_length)
    percent = 100 * (current / float(total))

    if COLORAMA_AVAILABLE:
        print(f'\r{Fore.CYAN}{prefix}: {Fore.YELLOW}|{bar}| {Fore.GREEN}{percent:.1f}%{Style.RESET_ALL}', end='')
    else:
        print(f'\r{prefix}: |{bar}| {percent:.1f}%', end='')

    if current == total:
        print()

def export_to_png(ascii_art, output_file, font_size=10):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow library could not be loaded!")
        return False

    lines = ascii_art.split('\n')

    max_width = max(len(line) for line in lines if line)
    height = len(lines)

    try:
        font = None
        for font_name in ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
                          '/System/Library/Fonts/Courier.dfont',
                          'C:\\Windows\\Fonts\\consola.ttf',
                          'C:\\Windows\\Fonts\\cour.ttf']:
            try:
                font = ImageFont.truetype(font_name, font_size)
                break
            except:
                continue

        if not font:
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()

    char_width = font_size * 0.6
    char_height = font_size * 1.2
    img_width = int(max_width * char_width)
    img_height = int(height * char_height)

    image = Image.new('RGB', (img_width, img_height), color='black')
    draw = ImageDraw.Draw(image)

    y_position = 0
    for line in lines:
        if not line:
            y_position += char_height
            continue

        if '\033[' in line:
            x_position = 0
            current_color = (255, 255, 255)
            i = 0
            text_buffer = ''

            while i < len(line):
                if line[i:i+2] == '\033[':
                    if text_buffer:
                        draw.text((x_position, y_position), text_buffer, font=font, fill=current_color)
                        x_position += len(text_buffer) * char_width
                        text_buffer = ''

                    end = line.find('m', i)
                    if end != -1:
                        ansi_code = line[i+2:end]

                        if ansi_code == '0':
                            current_color = (255, 255, 255)
                        elif ansi_code.startswith('38;2;'):
                            rgb = ansi_code.split(';')[2:5]
                            if len(rgb) == 3:
                                current_color = (int(rgb[0]), int(rgb[1]), int(rgb[2]))
                        elif ansi_code.startswith('38;5;'):
                            color_num = int(ansi_code.split(';')[2])
                            if color_num < 16:
                                basic_colors = [(0, 0, 0), (128, 0, 0), (0, 128, 0), (128, 128, 0),
                                              (0, 0, 128), (128, 0, 128), (0, 128, 128), (192, 192, 192),
                                              (128, 128, 128), (255, 0, 0), (0, 255, 0), (255, 255, 0),
                                              (0, 0, 255), (255, 0, 255), (0, 255, 255), (255, 255, 255)]
                                current_color = basic_colors[color_num] if color_num < len(basic_colors) else (255, 255, 255)
                            else:
                                current_color = (136, 136, 136)
                        elif ansi_code in ['30', '31', '32', '33', '34', '35', '36', '37']:
                            colors = {'30': (0, 0, 0), '31': (255, 0, 0), '32': (0, 255, 0), '33': (255, 255, 0),
                                    '34': (0, 0, 255), '35': (255, 0, 255), '36': (0, 255, 255), '37': (255, 255, 255)}
                            current_color = colors.get(ansi_code, (255, 255, 255))

                        i = end + 1
                    else:
                        i += 1
                else:
                    text_buffer += line[i]
                    i += 1

            if text_buffer:
                draw.text((x_position, y_position), text_buffer, font=font, fill=current_color)
        else:
            draw.text((0, y_position), line, font=font, fill=(255, 255, 255))

        y_position += char_height

    image.save(output_file, 'PNG')
    return True

def export_to_svg(ascii_art, output_file, font_size=10):
    lines = ascii_art.split('\n')

    max_width = max(len(line) for line in lines if line)
    height = len(lines)

    svg_width = max_width * font_size * 0.6
    svg_height = height * font_size * 1.2

    svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{svg_width}" height="{svg_height}" xmlns="http://www.w3.org/2000/svg">
    <rect width="100%" height="100%" fill="black"/>
    <style>
        text {{
            font-family: 'Courier New', monospace;
            font-size: {font_size}px;
            white-space: pre;
        }}
    </style>
'''

    y_position = font_size
    for line in lines:
        if not line:
            y_position += font_size * 1.2
            continue

        if '\033[' in line:
            x_position = 0
            current_color = '#FFFFFF'
            i = 0
            text_buffer = ''

            while i < len(line):
                if line[i:i+2] == '\033[':
                    if text_buffer:
                        svg_content += f'    <text x="{x_position * font_size * 0.6}" y="{y_position}" fill="{current_color}">{text_buffer}</text>\n'
                        x_position += len(text_buffer)
                        text_buffer = ''

                    end = line.find('m', i)
                    if end != -1:
                        ansi_code = line[i+2:end]

                        if ansi_code == '0':
                            current_color = '#FFFFFF'
                        elif ansi_code.startswith('38;2;'):
                            rgb = ansi_code.split(';')[2:5]
                            if len(rgb) == 3:
                                current_color = f'#{int(rgb[0]):02x}{int(rgb[1]):02x}{int(rgb[2]):02x}'
                        elif ansi_code.startswith('38;5;'):
                            color_num = int(ansi_code.split(';')[2])
                            if color_num < 16:
                                basic_colors = ['#000000', '#800000', '#008000', '#808000',
                                              '#000080', '#800080', '#008080', '#C0C0C0',
                                              '#808080', '#FF0000', '#00FF00', '#FFFF00',
                                              '#0000FF', '#FF00FF', '#00FFFF', '#FFFFFF']
                                current_color = basic_colors[color_num] if color_num < len(basic_colors) else '#FFFFFF'
                            else:
                                current_color = '#888888'
                        elif ansi_code in ['30', '31', '32', '33', '34', '35', '36', '37']:
                            colors = {'30': '#000000', '31': '#FF0000', '32': '#00FF00', '33': '#FFFF00',
                                    '34': '#0000FF', '35': '#FF00FF', '36': '#00FFFF', '37': '#FFFFFF'}
                            current_color = colors.get(ansi_code, '#FFFFFF')

                        i = end + 1
                    else:
                        i += 1
                else:
                    char = line[i]
                    if char == '<':
                        text_buffer += '&lt;'
                    elif char == '>':
                        text_buffer += '&gt;'
                    elif char == '&':
                        text_buffer += '&amp;'
                    else:
                        text_buffer += char
                    i += 1

            if text_buffer:
                svg_content += f'    <text x="{x_position * font_size * 0.6}" y="{y_position}" fill="{current_color}">{text_buffer}</text>\n'
        else:
            escaped_line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            svg_content += f'    <text x="0" y="{y_position}" fill="#FFFFFF">{escaped_line}</text>\n'

        y_position += font_size * 1.2

    svg_content += '</svg>'

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(svg_content)

    return True

def is_gif(image_path):
    return os.path.splitext(image_path)[1].lower() == '.gif'

def gif_to_ascii_frames(image_path, width=100, color_mode='none', charset='standard', inverse=False):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow library could not be loaded!")
        return None

    try:
        image = Image.open(image_path)

        total_frames = 0
        try:
            while True:
                total_frames += 1
                image.seek(total_frames)
        except EOFError:
            pass

        print(f"Processing {total_frames} frames...")

        image.seek(0)

        frames = []
        durations = []

        frame_count = 0
        try:
            while True:
                frame = image.copy()
                frame = resize_image(frame, width)

                if color_mode != 'none':
                    frame = frame.convert("RGB")
                    ascii_art = colored_to_ascii(frame, color_mode, charset, inverse)
                else:
                    frame = frame.convert("L")
                    ascii_art = grayscale_to_ascii(frame, charset, inverse)

                frames.append(ascii_art)

                duration = image.info.get('duration', 100)
                durations.append(duration / 1000.0)

                frame_count += 1

                print_progress_bar(frame_count, total_frames, prefix='Converting frames')

                image.seek(frame_count)
        except EOFError:
            pass

        print(f"Extracted {len(frames)} frames from GIF")
        return frames, durations

    except FileNotFoundError:
        print(f"File not found: {image_path}")
        return None
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return None

def display_animated_ascii(frames, durations, loop_count=3):
    if not frames:
        return

    print("\nPlaying ASCII animation... (Press Ctrl+C to stop)\n")
    time.sleep(1)

    try:
        for loop in range(loop_count):
            for frame, duration in zip(frames, durations):
                if platform.system() == "Windows":
                    os.system('cls')
                else:
                    os.system('clear')

                print(frame)

                time.sleep(duration)

        print("\nAnimation finished!")

    except KeyboardInterrupt:
        print("\n\nAnimation stopped by user.")

def run_all_combinations(image_path):
    if is_gif(image_path):
        print("All combinations mode is not available for GIF files!")
        return

    print("\nALL COMBINATIONS - Generating all combinations...\n")
    time.sleep(1)

    test_configs = []

    for charset_name in ASCII_CHARS_SETS.keys():
        test_configs.append({
            'name': f'Charset: {charset_name}',
            'charset': charset_name,
            'color_mode': 'none',
            'edge_mode': False,
            'inverse': False
        })

    for color in ['basic', '256', 'truecolor']:
        test_configs.append({
            'name': f'Color: {color}',
            'charset': 'standard',
            'color_mode': color,
            'edge_mode': False,
            'inverse': False
        })

    test_configs.append({
        'name': 'Edge Detection: ON',
        'charset': 'standard',
        'color_mode': 'none',
        'edge_mode': True,
        'inverse': False
    })

    test_configs.append({
        'name': 'Inverse Mode: ON',
        'charset': 'standard',
        'color_mode': 'none',
        'edge_mode': False,
        'inverse': True
    })

    test_configs.extend([
        {
            'name': 'Blocks + 256 Colors',
            'charset': 'blocks',
            'color_mode': '256',
            'edge_mode': False,
            'inverse': False
        },
        {
            'name': 'Detailed + TrueColor',
            'charset': 'detailed',
            'color_mode': 'truecolor',
            'edge_mode': False,
            'inverse': False
        },
        {
            'name': 'Edge + Inverse',
            'charset': 'standard',
            'color_mode': 'none',
            'edge_mode': True,
            'inverse': True
        },
        {
            'name': 'Dots + Inverse',
            'charset': 'dots',
            'color_mode': 'none',
            'edge_mode': False,
            'inverse': True
        }
    ])

    total = len(test_configs)
    results = []

    for idx, config in enumerate(test_configs, 1):
        print_progress_bar(idx, total, prefix='Generating variations')

        ascii_art = image_to_ascii(
            image_path,
            color_mode=config['color_mode'],
            charset=config['charset'],
            inverse=config['inverse'],
            edge_mode=config['edge_mode']
        )

        if ascii_art:
            results.append((config['name'], ascii_art))

        time.sleep(0.1)

    print("\n\n" + "="*100)
    print("ALL COMBINATIONS RESULTS".center(100))
    print("="*100 + "\n")

    for name, art in results:
        if COLORAMA_AVAILABLE:
            print(f"\n{Fore.CYAN}{'─'*100}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}> {name}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'─'*100}{Style.RESET_ALL}\n")
        else:
            print(f"\n{'─'*100}")
            print(f"> {name}")
            print(f"{'─'*100}\n")

        lines = art.split('\n')
        art_width = 100

        if COLORAMA_AVAILABLE:
            print(f"{Fore.YELLOW}╭{'─' * art_width}╮{Style.RESET_ALL}")

            for line in lines:
                if line:
                    print(f"{Fore.YELLOW}│{Style.RESET_ALL}{line.ljust(art_width)}{Fore.YELLOW}│{Style.RESET_ALL}")

            bottom_text = "termonalisa"
            left_part_len = art_width - len(bottom_text) - 2
            print(f"{Fore.YELLOW}╰{'─' * left_part_len}{Style.BRIGHT}{bottom_text}{Style.RESET_ALL}{Fore.YELLOW}──╯{Style.RESET_ALL}")
        else:
            print(f"╭{'─' * art_width}╮")

            for line in lines:
                if line:
                    print(f"│{line.ljust(art_width)}│")

            bottom_text = "termonalisa"
            left_part_len = art_width - len(bottom_text) - 2
            print(f"╰{'─' * left_part_len}\033[1m{bottom_text}\033[0m──╯")

    print(f"\n\n{'='*100}")
    save_all = input(f"\nSave all {len(results)} variations to files? (y/n): ").lower()

    if save_all == 'y' or save_all == 'yes':
        import os
        output_dir = "test_output"
        os.makedirs(output_dir, exist_ok=True)

        for idx, (name, art) in enumerate(results, 1):
            safe_name = name.replace(':', '_').replace(' ', '_').replace('+', 'and')
            filename = f"{idx:02d}_{safe_name}.txt"
            filepath = os.path.join(output_dir, filename)

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Configuration: {name}\n")
                f.write("="*80 + "\n\n")
                f.write(art)

        print(f"Saved {len(results)} files to {os.path.abspath(output_dir)}/")

    print("\nAll combinations completed!")

def get_image_path():
    print("\nYou can drag and drop the file here Or type the full path, e.g., /home/image.jpg")
    while True:
        image_path = input("\nImage path: ").strip().strip('"').strip("'")

        if not image_path:
            print("You can't leave it empty! Enter a file path.")
            continue

        if not os.path.exists(image_path):
            print(f"File not found: {image_path}")
            retry = input("Want to try again? (y/n): ").lower()
            if retry != 'y' and retry != 'yes':
                return None
            continue

        valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
        file_ext = os.path.splitext(image_path)[1].lower()

        if file_ext not in valid_extensions:
            print(f"File type not supported: {file_ext}")
            print(f"Supported formats: {', '.join(valid_extensions)}")
            retry = input("Want to try a different file? (y/n): ").lower()
            if retry != 'y' and retry != 'yes':
                return None
            continue

        return image_path

def main():
    print_header()

    if not check_python():
        sys.exit(1)

    if not check_dependencies():
        sys.exit(1)

    image_path = get_image_path()
    if not image_path:
        print("\nSee you later!")
        sys.exit(0)

    if COLORAMA_AVAILABLE:
        print(f"\n{Fore.CYAN}Mode Selection{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}───────────────────────────────{Style.RESET_ALL}")
    else:
        print("\nMode Selection")
        print("───────────────────────────────")

    print("  1. Normal Mode (choose your settings)")
    print("  2. All Combinations (generate all combinations)")

    while True:
        mode = input("\nSelect mode (1-2): ").strip()
        if mode in ['1', '2']:
            break
        print("Invalid choice! Please enter 1 or 2.")

    if mode == '2':
        run_all_combinations(image_path)
        print(f"\nIf you liked it, don't forget to star on GitHub: {GITHUB_URL}")
        sys.exit(0)

    is_gif_file = is_gif(image_path)

    charset = get_charset()

    if is_gif_file:
        edge_mode = False
        if COLORAMA_AVAILABLE:
            print(f"\n{Fore.YELLOW}Edge detection is not available for GIF animations.{Style.RESET_ALL}")
        else:
            print("\nEdge detection is not available for GIF animations.")
    else:
        edge_mode = get_edge_mode()

    inverse = get_inverse_mode()

    if edge_mode:
        color_mode = 'none'
        if COLORAMA_AVAILABLE:
            print(f"\n{Fore.YELLOW}Edge detection mode uses grayscale output.{Style.RESET_ALL}")
        else:
            print("\nEdge detection mode uses grayscale output.")
    else:
        color_mode = get_color_mode()

    print("\nCreating your masterpiece...\n")

    if is_gif_file:
        result = gif_to_ascii_frames(image_path, color_mode=color_mode, charset=charset, inverse=inverse)
        if result:
            frames, durations = result
            display_animated_ascii(frames, durations)

            save = input("\nWant to save all frames to files? (y/n): ").lower()
            if save == 'y' or save == 'yes':
                for i, frame in enumerate(frames):
                    output_file = f"ascii_frame_{i:04d}.txt"
                    with open(output_file, 'w', encoding='utf-8') as f:
                        f.write(frame)
                print(f"Saved {len(frames)} frames to ascii_frame_*.txt")
        else:
            print("\n Sorry, something went wrong!")
    else:
        ascii_art = image_to_ascii(image_path, color_mode=color_mode, charset=charset, inverse=inverse, edge_mode=edge_mode)

        if ascii_art:
            lines = ascii_art.split('\n')
            art_width = 100

            if COLORAMA_AVAILABLE:
                print(f"{Fore.YELLOW}╭{'─' * art_width}╮{Style.RESET_ALL}")

                for line in lines:
                    if line:
                        print(f"{Fore.YELLOW}│{Style.RESET_ALL}{line.ljust(art_width)}{Fore.YELLOW}│{Style.RESET_ALL}")

                bottom_text = "termonalisa"
                left_part_len = art_width - len(bottom_text) - 2
                print(f"{Fore.YELLOW}╰{'─' * left_part_len}{Style.BRIGHT}{bottom_text}{Style.RESET_ALL}{Fore.YELLOW}──╯{Style.RESET_ALL}")
            else:
                print(f"╭{'─' * art_width}╮")

                for line in lines:
                    if line:
                        print(f"│{line.ljust(art_width)}│")

                bottom_text = "termonalisa"
                left_part_len = art_width - len(bottom_text) - 2
                print(f"╰{'─' * left_part_len}\033[1m{bottom_text}\033[0m──╯")

            print("\nHere's your art!")
            print("Tip: Zoom out or make your terminal smaller for better viewing!")

            save = input("\nWant to save this image? (y/n): ").lower()
            if save == 'y' or save == 'yes':
                if COLORAMA_AVAILABLE:
                    print(f"\n{Fore.CYAN}Save Format{Style.RESET_ALL}")
                else:
                    print("\nSave Format")

                print("  1. TXT (plain text)")
                print("  2. SVG (vector graphics)")
                print("  3. PNG (image)")
                print("  4. All formats")

                while True:
                    format_choice = input("\nSelect format (1-4): ").strip()
                    if format_choice in ['1', '2', '3', '4']:
                        break
                    print("Invalid choice! Please enter 1-4.")

                if format_choice in ['1', '4']:
                    output_file = "ascii_art.txt"
                    with open(output_file, 'w', encoding='utf-8') as f:
                        f.write(ascii_art)
                    print(f"TXT saved to: {os.path.abspath(output_file)}")

                if format_choice in ['2', '4']:
                    output_file = "ascii_art.svg"
                    export_to_svg(ascii_art, output_file)
                    print(f"SVG saved to: {os.path.abspath(output_file)}")

                if format_choice in ['3', '4']:
                    output_file = "ascii_art.png"
                    if export_to_png(ascii_art, output_file):
                        print(f"PNG saved to: {os.path.abspath(output_file)}")
                    else:
                        print("Failed to save PNG")
        else:
            print("\n Sorry, something went wrong!")

    print(f"If you liked it, don't forget to star on GitHub: {GITHUB_URL}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTERMONALISA terminated.")
        sys.exit(0)
#
# ----------------------------------------------------------------------
# termonalisa - created by emre maras in samsun/atakum on october 2025.
# ----------------------------------------------------------------------