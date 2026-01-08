import qrcode

url=input("URL:").split()
filepath="Paste your file path "

qr=qrcode.QRCode()
qr.add_data(url)

img=qr.make_image()
img.save(filepath)