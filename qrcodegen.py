#!/usr/bin/env python3

# ============================================================
#           QRCode-payload-Generetor
# ============================================================
PAYLOAD_B = " insert text"
# ============================================================

OUT_PNG = "qrcode.png"


def make_qr(txt: str, path: str):
    import qrcode
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,
                       box_size=10, border=4)
    qr.add_data(txt)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    img.save(path)
    print(f"[gen] {path}  version={qr.version}  modules={qr.modules_count}")
    return img


def decode(img):
    try:
        import zxingcpp
        return [b.text for b in zxingcpp.read_barcodes(img)]
    except Exception:
        pass
    try:
        import cv2
        txt, _, _ = cv2.QRCodeDetector().detectAndDecode(
            cv2.imread(OUT_PNG))
        return [txt] if txt else []
    except Exception:
        return []


if __name__ == "__main__":
    img = make_qr(PAYLOAD_B, OUT_PNG)
    print(f"[decode] B -> {decode(img)}")
