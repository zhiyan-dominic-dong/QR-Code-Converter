import segno
import questionary
import tkinter as tk
from tkinter import filedialog


def segnoQR_sizeQR(text, fullQR):
    return segno.make(text, micro=(fullQR == "2"))


def get_save_path(fileextension):
    ext_map = {
        "1": ("svg", [("SVG image", "*.svg")], "qrcode.svg"),
        "2": ("png", [("PNG image", "*.png")], "qrcode.png"),
    }

    if fileextension not in ext_map:
        return None

    ext, filetypes, default_name = ext_map[fileextension]

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    root.update()

    path = filedialog.asksaveasfilename(
        title="Save QR Code",
        defaultextension=f".{ext}",
        filetypes=filetypes,
        initialfile=default_name,
    )

    root.destroy()
    return path or None


def segnoQR_export(fileextension, qrcodemaker):
    save_path = get_save_path(fileextension)
    if not save_path:
        return None

    try:
        qrcodemaker.save(save_path, scale=5)
        return True
    except Exception:
        return False


def main():
    print("Welcome to QR Code Converter.\nThis program is licensed under BSD-3-Clause license")

    text = questionary.text("Enter your text below:").ask()
    print("Text entered:", text)

    fullQR = questionary.select(
        "Full QR or smallest possible?",
        choices=[
            questionary.Choice(title="Full QR", value="1"),
            questionary.Choice(title="Smallest QR Possible", value="2"),
        ],
    ).ask()

    fileextension = questionary.select(
        "File type:",
        choices=[
            questionary.Choice(title="svg", value="1"),
            questionary.Choice(title="png", value="2"),
        ],
    ).ask()

    qrcodemaker = segnoQR_sizeQR(text, fullQR)
    result = segnoQR_export(fileextension, qrcodemaker)

    print("success" if result else "cancelled or failed")


if __name__ == "__main__":
    main()
