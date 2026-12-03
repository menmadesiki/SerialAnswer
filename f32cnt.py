import struct

value = float(input("角度："))
raw = struct.pack("<f", value)

print(raw.hex(" ").upper())

raw1 = struct.pack("<f", 305.8)
print(raw1.hex(" ").upper())
raw2 = struct.pack("<f", 177.7)
print(raw2.hex(" ").upper())
raw3 = struct.pack("<f", 240.2)
print(raw3.hex(" ").upper())

