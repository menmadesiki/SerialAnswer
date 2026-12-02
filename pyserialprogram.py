import serial

port = serial.Serial('/dev/pts/1')
port.write(bytes.fromhex("A5 5A 03 02 31 00 D8 47"))

