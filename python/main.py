import ctypes
import os
import platform

system = platform.system()

if system == "Windows":
    lib_name = "mylib.dll"
elif system == "Linux":
    lib_name = "libmylib.so"
elif system == "Darwin":
    lib_name = "libmylib.dylib"
else:
    raise OSError("Unsupported operating system")

lib_path = os.path.abspath(f"../src/{lib_name}")
lib = ctypes.CDLL(lib_path)

lib.process_all.argtypes = [
    ctypes.c_int,
    ctypes.c_float,
    ctypes.c_double,
    ctypes.c_char_p
]
lib.process_all.restype = ctypes.c_double

a = 10
b = 2.5
c = 7.25
text = "Hello"

result = lib.process_all(a, b, c, text.encode("utf-8"))

print(f"Input values: int={a}, float={b}, double={c}, string='{text}'")
print(f"Result = {result}")