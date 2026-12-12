import platform
from ctypes import c_void_p, c_char_p, c_size_t, c_uint, c_ubyte, POINTER, CDLL, Structure
from importlib.resources import as_file, files
from pathlib import Path


def _library_filename(name: str) -> str:
    system = platform.system()
    ext = ".so"
    if system == "Windows":
        ext = ".dll"
    if system == "Darwin":
        ext = ".dylib"
    return name + ext


def load_shared_library(
        package: str,
        name: str,
) -> CDLL:
    resource = files(package) / _library_filename(name)

    with as_file(resource) as path:
        return CDLL(Path(path))


libtguy = load_shared_library(__package__, "libtguy")
TrashGuyStateP = c_void_p
FILE_p = c_void_p


class TGStrView(Structure):
    _fields_ = [('str', POINTER(c_ubyte)), ('len', c_size_t)]

    def __repr__(self):
        return '({0}, {1})'.format(self.str, self.len)


TGStrViewP = POINTER(TGStrView)

tguy_from_utf8_ex = libtguy.tguy_from_utf8_ex
tguy_from_utf8_ex.restype = TrashGuyStateP
tguy_from_utf8_ex.argtypes = (c_char_p, c_size_t, c_uint,
                              c_char_p, c_size_t,
                              c_char_p, c_size_t,
                              c_char_p, c_size_t,
                              c_char_p, c_size_t)

tguy_from_cstr_arr_ex = libtguy.tguy_from_cstr_arr_ex
tguy_from_cstr_arr_ex.restype = TrashGuyStateP
tguy_from_cstr_arr_ex.argtypes = (POINTER(c_char_p), c_size_t, c_uint,
                                  c_char_p, c_size_t,
                                  c_char_p, c_size_t,
                                  c_char_p, c_size_t,
                                  c_char_p, c_size_t)

tguy_free = libtguy.tguy_free
tguy_free.restype = None
tguy_free.argtypes = (TrashGuyStateP,)

tguy_set_frame = libtguy.tguy_set_frame
tguy_set_frame.restype = None
tguy_set_frame.argtypes = (TrashGuyStateP, c_uint)

tguy_get_string = libtguy.tguy_get_string
tguy_get_string.restype = c_char_p
tguy_get_string.argtypes = (TrashGuyStateP, POINTER(c_size_t))

tguy_get_bsize = libtguy.tguy_get_bsize
tguy_get_bsize.restype = c_size_t
tguy_get_bsize.argtypes = (TrashGuyStateP,)

tguy_get_frames_count = libtguy.tguy_get_frames_count
tguy_get_frames_count.restype = c_uint
tguy_get_frames_count.argtypes = (TrashGuyStateP,)

tguy_get_arr = libtguy.tguy_get_arr
tguy_get_arr.restype = TGStrViewP
tguy_get_arr.argtypes = (TrashGuyStateP, POINTER(c_size_t))

tguy_get_frame_state = libtguy.tguy_get_frame_state
tguy_get_frame_state.restype = None
tguy_get_frame_state.argtypes = (TrashGuyStateP, POINTER(c_uint), POINTER(c_uint), POINTER(c_uint), POINTER(c_uint))

tguy_set_pos = libtguy.tguy_set_pos
tguy_set_pos.restype = c_uint
tguy_set_pos.argtypes = (TrashGuyStateP, c_uint, c_uint, c_uint)

tguy_get_version = libtguy.tguy_get_version
tguy_get_version.restype = c_uint
tguy_get_version.argtypes = ()

def to_ver(major, minor, patch): return (major << 16) | (minor << 8) | patch

tguy_version = tguy_get_version()
if tguy_get_version() < to_ver(0,20,0):
    raise ValueError("Expected libtguy 0.20")
