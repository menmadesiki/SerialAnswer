import serial

port = serial.Serial('/dev/pts/1')
#开头带A5 5A 03 取样 02 底账 03 定向20 观测30 确认40

#text = bytes.fromhex("A5 5A 03 20 29 04 00 00 B4 42 1E D9")
#port.write(text)

#firsstep = bytes.fromhex("A5 5A 03 01 01 00 65 20 10 21")
#铭牌
#port.write(firsstep)

initial = bytes.fromhex("A5 5A")

#线栏的「无校验」指串口的奇偶校验位。每个请求帧和应答帧均带有独立的 CRC。参与计算的字段按发送顺序为 VER、TYPE、SEQ、LEN 和 DATA，共 4 + LEN 个原始字节。载荷为空时，最后一个参与计算的字节为 LEN 的 00。

#帧的 16 位余数初值为 0xFFFF。每读入一个字节，将该字节左移 8 位，与余数异或。随后执行 8 轮移位。每轮先记录余数的最高位，再将余数左移一位，保留低 16 位。若移位前的最高位为 1，再将余数与多项式 0x1021 异或。所得余数用于下一个字节的计算。输入和输出均不作位反射，末尾异或值为 0x0000。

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
#print(crc(bytes.fromhex("03 02 31 00")))
#srwt("03 01 00 00")
#铭牌
#srwt("03 20 05 04 66 E6 98 43")
#样本1的1000峰值
#srwt("03 02 06 00")
#测通道号 01
#srwt("03 20 08 04 33 B3 31 43")
#样本2的1000峰值
#srwt("03 02 09 00")
#测样本2通道号02 
#srwt("03 20 11 04 33 33 70 43")
#样本3的1000峰值
#srwt("03 02 12 00")
#测样本3通道号03 
srwt("03 30 13 1C 03 01 00 01 66 E6 98 43 E8 03 02 00 02 33 B3 31 43 E8 03 03 00 03 33 33 70 43 E8 03")
#三个留底账
srwt("03 40 14 00")
#确认合相
