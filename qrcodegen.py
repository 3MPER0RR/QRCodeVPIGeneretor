import marimo
app = marimo.App()

def _():
    import subprocess, sys
    subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                    "qrcode", "pillow", "zxing-cpp", "opencv-python-headless"], check=True)
    return

def _():
    # ============================================================
    #              QRCode-payload-Generetor
    # ============================================================
    PAYLOAD_B = "insert text"
    # ============================================================

    import qrcode
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,
                       box_size=10, border=4)
    qr.add_data(PAYLOAD_B)
    qr.make(fit=True)
    img_b = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    img_b.save("B_istruzione.png")
    print(f"[gen] B_istruzione.png  version={qr.version}  modules={qr.modules_count}")
    return img_b, PAYLOAD_B

def _(img_b):
    import zxingcpp
    decoded = [b.text for b in zxingcpp.read_barcodes(img_b)]
    print("[decode] B ->", decoded)
    return decoded,

def _(img_b):
    import marimo as mo
    return mo.image("B_istruzione.png"),

if __name__ == "__main__":
    app.run()
