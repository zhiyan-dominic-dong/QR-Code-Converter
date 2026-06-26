import segno

def QRCode(text, micro, version, error):
    if micro and version != 0:
        version = f"M{version}"  # segno expects 'M1'-'M4', not bare ints

    if version == "M1":
        qrcode = segno.make(text, micro=micro, version=version)  # M1 doesn't accept an error param
    elif version == 0:
        qrcode = segno.make(text, micro=micro, error=error)
    else:
        qrcode = segno.make(text, micro=micro, version=version, error=error)

    qrcode.save('qrcode.png', scale=8)
    return qrcode

def get_text_input():
    while True:
        text = input("Enter a string \n")
        if text.strip() != "":
            return text
        print("Error: text cannot be empty. Please try again.\n")

def get_microqr_choice():
    while True:
        choice = input("Need MicroQR? \n 1 | Yes \n 2 | No \n")
        if choice in ("1", "2"):
            return choice == "1"
        print("Error: please enter 1 or 2.\n")

def get_qr_size(micro):
    max_version = 4 if micro else 40
    while True:
        size = input(f"Type Number for Size of QR Code: \n 0       | System Default (Smallest Possible Based on Text) \n 1 to {max_version} | Smaller number -> Low Data per QR \n           Higher Number -> Higher Data per QR \n")
        if size.isdigit() and 0 <= int(size) <= max_version:
            return int(size)
        print(f"Error: please enter a whole number between 0 and {max_version}.\n")

def get_correction_level(micro, version):
    if micro and version == 1:
        print("Note: Micro QR version M1 does not support error correction. Skipping this step.\n")
        return None
    if micro:
        valid_levels = {"L", "M", "Q"}
        prompt = "Error Correction Level \n L | lowest (7%) \n M | Medium (15%) \n Q | Quartile (25%) \n(Note: H is not available for Micro QR Codes)\n"
    else:
        valid_levels = {"L", "M", "Q", "H"}
        prompt = "Error Correction Level \n L | lowest (7%) \n M | Medium (15%) \n Q | Quartile (25%) \n H | Highest (30%) \n"
    while True:
        level = input(prompt)
        level_upper = level.strip().upper()
        if level_upper in valid_levels:
            return level_upper
        print(f"Error: please enter one of {', '.join(sorted(valid_levels))}.\n")

def get_yes_no(prompt):
    while True:
        choice = input(prompt)
        if choice in ("1", "2"):
            return choice == "1"
        print("Error: please enter 1 or 2.\n")


textinput = get_text_input()
microqr = get_microqr_choice()
qrsize = get_qr_size(microqr)
correction_level = get_correction_level(microqr, qrsize)

while True:
    try:
        result = QRCode(textinput, microqr, qrsize, correction_level)
        print(f"QR code saved as qrcode.png (micro={microqr}, version={qrsize if qrsize != 0 else 'auto'}, error={correction_level}) to the root folder of this program.")
        break
    except ValueError as e:
        error_message = str(e)
        if microqr and "too large" in error_message.lower():
            print(f"\nThat combination doesn't work: {error_message}")
            print("Your text is too long to fit in any Micro QR Code, regardless of size or error correction.\n")
            retry = get_yes_no("Switch to a regular QR Code instead? \n 1 | Yes \n 2 | No, let me re-enter my text \n")
            if retry:
                microqr = False
                qrsize = get_qr_size(microqr)
                correction_level = get_correction_level(microqr, qrsize)
            else:
                textinput = get_text_input()
                microqr = get_microqr_choice()
                qrsize = get_qr_size(microqr)
                correction_level = get_correction_level(microqr, qrsize)
        else:
            print(f"\nThat combination doesn't work: {error_message}")
            print("Let's fix the size and correction level.\n")
            qrsize = get_qr_size(microqr)
            correction_level = get_correction_level(microqr, qrsize)
    except Exception as e:
        print(f"\nSomething unexpected went wrong: {e}")
        print("Please try again.\n")
        textinput = get_text_input()
        microqr = get_microqr_choice()
        qrsize = get_qr_size(microqr)
        correction_level = get_correction_level(microqr, qrsize)