# QR Code Generator — v0.1.0 (Pre-Alpha)

A simple command-line Python tool for generating QR codes and Micro QR codes, built on top of the [`segno`](https://pypi.org/project/segno/) library.

> **Status:** Pre-Alpha. This is an early, actively-changing build intended for personal testing and iteration — not for production use. Expect breaking changes between versions.

---

## Overview

This program walks a user through a series of prompts in the terminal to configure and generate a QR code, then saves the result as a PNG image. It supports both standard QR codes and Micro QR codes, with configurable size (version) and error correction level, and includes validation and recovery logic for invalid or incompatible combinations of settings.

## How It Works

The program runs through four sequential input prompts, then attempts to generate the QR code:

1. **Text input** (`get_text_input`) — Asks the user for the string to encode. Re-prompts on empty input.
2. **Micro QR choice** (`get_microqr_choice`) — Asks whether the user wants a standard QR code or a Micro QR code. Returns a boolean (`True` for Micro, `False` for standard).
3. **Size / version** (`get_qr_size`) — Asks for a QR "version," which determines how much data the code can hold:
   - Standard QR: versions `1`–`40`, or `0` for automatic (smallest version that fits the text).
   - Micro QR: versions `1`–`4` (internally mapped to `M1`–`M4`), or `0` for automatic.
4. **Error correction level** (`get_correction_level`) — Asks for an error correction level (`L`, `M`, `Q`, or `H`):
   - Standard QR supports all four levels.
   - Micro QR supports only `L`, `M`, `Q` (no `H`).
   - Micro QR version `M1` supports **no error correction at all** — this step is skipped automatically if `M1` is selected.

Once all four values are collected, `QRCode()` calls `segno.make()` with the appropriate arguments and saves the output as `qrcode.png` at 8x pixel scale (so the image is large enough to be scannable, rather than the 1-pixel-per-module default).

### Error Recovery

Because not every combination of `micro` + `version` + `error` is valid, the program wraps the generation step in a retry loop:

- If `segno.make()` raises a `ValueError` because the input text is simply **too large to fit in any Micro QR code**, the user is offered a choice: switch to a standard QR code, or re-enter a shorter string.
- If `segno.make()` raises a `ValueError` for any other reason (e.g. an invalid version/error-level combination), the user is re-prompted for just the size and error correction level, without needing to retype their text.
- Any other unexpected exception (e.g. a file permission error while saving) is caught by a general exception handler, which restarts the full input sequence.

This means the program will keep prompting the user toward a *valid* configuration rather than crashing outright.

## Requirements

- Python 3.x
- [`segno`](https://pypi.org/project/segno/) library

Install the dependency with:

```bash
pip install segno
```

## Usage

Run the script and follow the prompts:

```bash
python qrcode_generator.py
```

Example session:

```
Enter a string
https://example.com

Need MicroQR?
 1 | Yes
 2 | No
2

Type Number for Size of QR Code:
 0       | System Default (Smallest Possible Based on Text)
 1 to 40 | Smaller number -> Low Data per QR
           Higher Number -> Higher Data per QR
0

Error Correction Level
 L | lowest (7%)
 M | Medium (15%)
 Q | Quartile (25%)
 H | Highest (30%)
m

QR code saved as qrcode.png (micro=False, version=auto, error=M)
```

The resulting image is saved as `qrcode.png` in the current working directory, overwriting any existing file of the same name.

## Known Limitations (v0.1.0)

- **Fixed output filename.** Every run saves to `qrcode.png`, overwriting the previous file. No support yet for custom filenames or output paths.
- **No support for colors/styling.** Output is a default black-and-white QR code; no custom colors, logos, or styling options.
- **No CLI arguments / flags.** All configuration happens through interactive prompts; there's no way to run the script non-interactively (e.g. via command-line flags or a config file).
- **Pixel scale is hardcoded.** The image scale (`8`) is fixed in code and not user-configurable.
- **No automated tests.** Validation has been done manually through interactive testing; no test suite exists yet.
- **Single QR code per run.** The script generates one QR code and exits; no batch generation support.

### Version History
#### [0.1.0] — Pre-Alpha (Initial Release) (2026 June-26)
##### Added
- Interactive CLI flow for text input, Micro QR selection, version/size selection, and error correction level selection.
- Input validation loops for all four prompts.
- Support for both standard QR codes (versions 1–40) and Micro QR codes (versions M1–M4).
- Correct mapping of Micro QR version format (`M1`–`M4`) for `segno`.
- Restricted error correction options based on QR type (no `H` for Micro QR; no error correction for M1).
- Retry/recovery logic for invalid version/error-level combinations.
- Graceful handling of "text too large for any Micro QR code" with an option to switch to a standard QR code.
- General exception handling as a fallback safety net.
- Output saved as `qrcode.png` at 8x pixel scale for readability.
