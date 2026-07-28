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


def get_messages(locale):
    if locale == "zh":
        return {
            "welcome": "欢迎使用 QR Code Converter.\n本程序使用 BSD-3-Clause 许可证。",
            "language": "请选择语言 / Choose language",
            "prompt_text": "请输入要转换的文本：",
            "entered_text": "输入内容：{text}",
            "prompt_full": "完整二维码还是最小二维码？",
            "full_qr": "完整二维码",
            "small_qr": "最小二维码",
            "prompt_type": "文件类型：",
            "prompt_continue": "还想继续吗？",
            "continue_yes": "是",
            "continue_no": "否",
            "success": "成功",
            "failure": "已取消或失败",
            "no_text": "未输入文本。正在退出。",
            "cancelled": "已取消选择。正在退出。",
            "close": "现在可以关闭程序了。",
            "interrupt": "\n程序被中断。正在退出。",
        }

    return {
        "welcome": "Welcome to QR Code Converter.\nThis program is licensed under BSD-3-Clause license",
        "language": "Choose language / 选择语言",
        "prompt_text": "Enter your text below:",
        "entered_text": "Text entered: {text}",
        "prompt_full": "Full QR or smallest possible?",
        "full_qr": "Full QR",
        "small_qr": "Smallest QR Possible",
        "prompt_type": "File type:",
        "prompt_continue": "Would you like to do more?",
        "continue_yes": "Yes",
        "continue_no": "No",
        "success": "success",
        "failure": "cancelled or failed",
        "no_text": "No text entered. Exiting.",
        "cancelled": "Selection cancelled. Exiting.",
        "close": "You can now close the program.",
        "interrupt": "\nProgram interrupted. Exiting.",
    }


def main():
    language = questionary.select(
        "Choose language / 选择语言",
        choices=[
            questionary.Choice(title="English", value="en"),
            questionary.Choice(title="简体中文", value="zh"),
        ],
    ).ask()
    if language is None:
        language = "en"

    messages = get_messages(language)
    print(messages["welcome"])

    while True:
        try:
            text = questionary.text(messages["prompt_text"]).ask()
            if text is None:
                print(messages["no_text"])
                break
            print(messages["entered_text"].format(text=text))

            fullQR = questionary.select(
                messages["prompt_full"],
                choices=[
                    questionary.Choice(title=messages["full_qr"], value="1"),
                    questionary.Choice(title=messages["small_qr"], value="2"),
                ],
            ).ask()
            if fullQR is None:
                print(messages["cancelled"])
                break

            fileextension = questionary.select(
                messages["prompt_type"],
                choices=[
                    questionary.Choice(title="svg", value="1"),
                    questionary.Choice(title="png", value="2"),
                ],
            ).ask()
            if fileextension is None:
                print(messages["cancelled"])
                break

            qrcodemaker = segnoQR_sizeQR(text, fullQR)
            result = segnoQR_export(fileextension, qrcodemaker)

            print(messages["success"] if result else messages["failure"])

            continue_choice = questionary.select(
                messages["prompt_continue"],
                choices=[
                    questionary.Choice(title=messages["continue_yes"], value="1"),
                    questionary.Choice(title=messages["continue_no"], value="2"),
                ],
            ).ask()

            if continue_choice == "2":
                print(messages["close"])
                break
        except KeyboardInterrupt:
            print(messages["interrupt"])
            break


if __name__ == "__main__":
    main()
