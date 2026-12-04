# BLOOM

**A flower that blooms into love, one character at a time.**

BLOOM is a procedural ASCII art animation written in Python. A stem grows, ten colorful petals unfold, and a glowing heart emerges from the flower, rising and beating as particles sparkle around it. The scene fades out and repeats every 12 seconds.

Every frame is generated in real time using mathematics and text characters. No images, videos, or external graphics libraries are used.

## Features

- Animated stem, leaves, and blooming flower
- Ten petals with continuously changing rainbow colors
- Rising, pulsing heart with a subtle glow
- Animated sparkling particles
- 24-bit RGB terminal colors
- Automatic adaptation to terminal size
- Seamless repeating animation with a fade-out
- No third-party Python dependencies

## Requirements

- Python 3.6 or newer (a current Python 3 release is recommended)
- A terminal that supports ANSI escape sequences and, ideally, 24-bit color
- A terminal window at least 36 columns wide and 18 lines tall

Linux, macOS, and ANSI-compatible Windows terminals can run the script. A larger terminal is recommended for better visual detail.

## Getting Started

Download `bloom.py` and open a terminal in the directory containing it.

```bash
python3 bloom.py
```

On Windows, you can also use:

```powershell
py bloom.py
```

Press **Ctrl+C** to stop the animation and return to your terminal. No `pip install` is necessary.

## How It Works

BLOOM treats the terminal as a two-dimensional coordinate grid. For each character position, the program evaluates mathematical shapes, calculates brightness and color, and renders the result using characters of different densities.

| Component | Technique |
| --- | --- |
| Stem and leaves | Time-based interpolation and rotated ellipses |
| Flower petals | Rotated ellipses and staggered opening times |
| Heart | Implicit heart equation |
| Heartbeat and movement | Sine waves and smooth interpolation |
| Sparkles | Procedurally positioned particles |
| Color | HSV-to-RGB conversion |
| Rendering | ASCII character density and ANSI escape sequences |

The character palette, from darkest to brightest, is:

```text
 .,:;*oO#%@
```

The heart is defined by the equation:

```text
(x^2 + y^2 - 1)^3 - x^2 * y^3 <= 0
```

The program changes the scale and position of this equation over time to create the rising and beating effect.

## Project Structure

```text
BLOOM/
├── bloom.py     # Animation, geometry, color, and terminal rendering
└── README.md    # Project documentation
```

## Customization

You can modify the animation directly in `bloom.py`:

| Setting | Location |
| --- | --- |
| Loop duration and animation stages | `phase` and timing expressions in `scene()`; adjust together |
| Petal colors | Hue calculation inside the petal rendering loop |
| Heart size | `heart_scale` |
| Heartbeat speed | `math.sin(t*4.4)` in `pulse` |
| ASCII characters | `CHARS` |
| Maximum resolution | `rows` and `cols` in `main()` |
| Frame delay | `time.sleep(.045)` in `main()` |

## Technologies

Python, procedural geometry, trigonometry, HSV color theory, particle animation, and terminal graphics.

## Troubleshooting

- **The animation does not appear:** Run the script inside an actual terminal rather than an IDE output panel or redirected output.
- **The terminal is too small:** Enlarge the window or reduce the terminal font size.
- **Colors look incorrect:** Use a terminal with true-color ANSI support.

---

*BLOOM is an exploration of how code, mathematics, and creativity can turn ordinary text into living artwork.*
