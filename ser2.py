import serial

port = serial.Serial('/dev/pts/1')
initial = bytes.fromhex("A5 5A")



def crc(a:bytes):
	crc = 0xFFFF
	for i in a:
		crc = (i << 8) ^ crc
		for index in range(8):
			if crc & 0x8000:
				h = 1
			else:
				h = 0
			crc <<= 1
			crc = crc & 0xFFFF
			if h == 1:
				crc ^= 0x1021
	crc ^= 0x0000
	return crc.to_bytes(2,'little')
def srwt(a):
	fsstp = bytes.fromhex(a)
	port.write(initial + fsstp + crc(fsstp))

#srwt("03 20 15 04 00 80 4A 43") 05
#srwt("03 02 06 00")
#srwt("03 20 10 04 CD CC 94 42") 04
#srwt("03 02 14 00")
#srwt("03 20 04 04 CD CC A5 43") 02
#srwt("03 30 18 1C 03 05 00 01 00 80 4A 43 E8 03 04 00 02 CD CC 94 42 E8 03 02 00 03 CD CC A5 43 E8 03")
srwt("03 40 20 00")
