import qrcode # install pillow as it creates file in jpg or png if using qrcode module
data=input('Enter the Url here:').strip()
filename=input('Enter the file name to be created:').strip()

qr=qrcode.QRCode(box_size=10,border=4)
qr.add_data(data)
image=qr.make_image(fill_color='black',black_color='white')
image.save(filename)
print(f' Succesfully file is created {filename}')
