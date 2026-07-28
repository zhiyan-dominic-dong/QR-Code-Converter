# Python QR Code Converter

A simple command-line QR code generator written in Python. It allows users to quickly convert text into a QR code and save it as either an **SVG** or **PNG** image using a graphical file save dialog.

## Features

* Generate QR codes from any text input.
* Choose between:

  * **Full QR Code**
  * **Smallest QR Code Possible (Micro QR when supported)**
* Export as:

  * SVG
  * PNG
* Select a custom save location through a native Windows file dialog.
* Lightweight and easy to use.

## Requirements

* Python 3.10 or later (recommended)
* Windows 10 or later

> **Note:** Windows 8.1 and earlier may work but are not officially supported.

## Dependencies

This project uses the following Python libraries:

* segno
* questionary
* tkinter (included with most Python installations)

Install the required packages with:

```bash
pip install segno questionary
```

## Usage

Run the program from the command line:

```bash
python main.py
```

The application will guide you through the following steps:

1. Enter the text you want to convert into a QR code.
2. Choose the QR code type:

   * **Full QR**
   * **Smallest QR Possible**
3. Choose the output format:

   * SVG
   * PNG
4. Select where to save the generated QR code.
5. The program generates and saves the QR code.

## Example

```
Welcome to QR Code Converter.
This program is licensed under BSD-3-Clause license

Enter your text below:
https://example.com

Full QR or smallest possible?
> Full QR

File type?
> PNG

success
```

## Project Structure

```
Python-QR-Code-Converter/
│
├── main.py
├── README.md
└── LICENSE
```

## License

This project is licensed under the **BSD 3-Clause License**.

See the `LICENSE` file for the complete license text.

## Future Plans

* Allow generating multiple QR codes without restarting the application.
* Support additional output formats.
* Add customizable QR code colors.
* Add customizable image scale.
* Improve error handling and user feedback.
* Package the application as a standalone Windows executable.

## Acknowledgements

This project is built with:

* **Segno** for QR code generation.
* **Questionary** for interactive command-line prompts.
* **Tkinter** for the native file save dialog.
