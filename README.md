# Python QR Code Converter
A simple command-line QR code generator written in Python. It allows users to quickly convert text into a QR code and save it as either an **SVG** or **PNG** image using default save dialog.

## Features
* Generate QR codes from any text given.
* Can choose between Full QR or Micro QR when supported:
* Can export as either SVG or PNG file.
* Select a custom save location through a native file saving dialog.

## Requirements
* Latest version of Python assumed.
* Any major Integrated Development Environment that support Python.

## Dependencies
This project uses the following Python libraries:
* [Segno](https://pypi.org/project/segno/)
* [questionary](https://pypi.org/project/questionary/)
* tkinter

## Usage
Simply run the Python file itself with Python and the library installed or open it via any major IDE. The application will have intuitive instruction to guide your whole process:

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

* [x] Allow generating multiple QR codes without restarting the application.
* [ ] Support additional output formats.
* [ ] Add customizable QR code colors.
* [ ] Add customizable image scale.
* [ ] Improve error handling and user feedback.
* [ ] Package the application as a standalone Windows executable.

## Acknowledgements
This project is built with:
* **Segno** for QR code generation.
* **Questionary** for interactive command-line prompts.
* **Tkinter** for the native file save dialog.
Thank you for the opensource community for building high quality Python library.
