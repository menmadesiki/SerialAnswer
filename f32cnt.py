import struct

value = float(input("角度："))
raw = struct.pack("<f", value)

print(raw.hex(" ").upper())
