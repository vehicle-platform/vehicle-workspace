"""Minimal ngspice driver over ctypes, using the libngspice that ships with KiCad (no extra install)."""
import ctypes as C
import math
import os

LIB = "/Applications/KiCad/KiCad.app/Contents/PlugIns/sim/libngspice.dylib"


class VecInfo(C.Structure):
    _fields_ = [("v_name", C.c_char_p), ("v_type", C.c_int), ("v_flags", C.c_short), ("v_realdata", C.POINTER(C.c_double)),
                ("v_compdata", C.c_void_p), ("v_length", C.c_int)]


class Spice:
    def __init__(self):
        self.lib = C.CDLL(LIB)
        self.log = []
        SEND = C.CFUNCTYPE(C.c_int, C.c_char_p, C.c_int, C.c_void_p)
        STAT = C.CFUNCTYPE(C.c_int, C.c_char_p, C.c_int, C.c_void_p)
        EXIT = C.CFUNCTYPE(C.c_int, C.c_int, C.c_bool, C.c_bool, C.c_int, C.c_void_p)
        DATA = C.CFUNCTYPE(C.c_int, C.c_void_p, C.c_int, C.c_int, C.c_void_p)
        INIT = C.CFUNCTYPE(C.c_int, C.c_void_p, C.c_int, C.c_void_p)
        BG = C.CFUNCTYPE(C.c_int, C.c_bool, C.c_int, C.c_void_p)
        self._cb = (SEND(lambda s, i, u: self.log.append(s.decode(errors="ignore")) or 0), STAT(lambda s, i, u: 0),
                    EXIT(lambda a, b, c, d, u: 0), DATA(lambda a, b, c, u: 0), INIT(lambda a, b, u: 0), BG(lambda a, b, u: 0))
        self.lib.ngGet_Vec_Info.restype = C.POINTER(VecInfo)
        self.lib.ngSpice_AllVecs.restype = C.POINTER(C.c_char_p)
        self.lib.ngSpice_Init(*self._cb, None)

    def run(self, netlist):
        self.log.clear()
        lines = [l.encode() for l in netlist.strip().split("\n")] + [b".end", None]
        arr = (C.c_char_p * len(lines))(*lines)
        self.lib.ngSpice_Command(b"destroy all")
        self.lib.ngSpice_Circ(arr)
        self.lib.ngSpice_Command(b"run")
        return self

    def vec(self, name):
        p = self.lib.ngGet_Vec_Info(name.encode())
        if not p:
            raise KeyError(name + "\n" + "\n".join(self.log[-6:]))
        v = p.contents
        return [v.v_realdata[i] for i in range(v.v_length)]

    def text(self):
        return "\n".join(self.log)


def minmax(xs):
    return min(xs), max(xs)
