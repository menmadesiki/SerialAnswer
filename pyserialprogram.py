import serial

port = serial.Serial('/dev/pts/1')
#开头带A5 5A 03 取样 02 底账 03 定向20 观测30 确认40
text = bytes.fromhex("A5 5A 03 20 29 04 00 00 B4 42 1E D9")
port.write(text)
#firsstep = bytes.fromhex("A5 5A 03 01 01 00 65 20 10 21")
#铭牌
#port.write(firsstep)

