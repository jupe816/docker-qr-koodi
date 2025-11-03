import qrcode

def create_qr(data="https://example.com", filename="qrcode.png"):
    img = qrcode.make(data)
    img.save(filename)
    print(f"QR-koodi luotu ja tallennettu tiedostoon: {filename}")

if __name__ == "__main__":
    create_qr()