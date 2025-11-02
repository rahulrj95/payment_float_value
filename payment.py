import qrcode
upi_id = input("enter your upi id = ")
amo = input("enter your amount = ")
amount = float(amo)
#phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
phonepe_url = f'upi://pay?pa={upi_id}&am={amount}&cu=INR'
#phonepe_url = "upi://pay?pa=rrk281295@axl&am=300.00&cu=INR"
phonepe_qr = qrcode.make(phonepe_url)
# phonepe_qr.save('rj.png')
phonepe_qr.show()
