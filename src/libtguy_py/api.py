import weakref
from ctypes import c_char_p, c_uint, string_at, pointer
from typing import Union, Sequence, Optional

from ._native import TrashGuyStateP, tguy_get_frame_state, tguy_set_pos, tguy_get_string, tguy_get_arr, tguy_set_frame, \
    tguy_get_frames_count, tguy_free, tguy_from_cstr_arr_ex, tguy_from_utf8_ex, tguy_version

from importlib.metadata import version

__version__ = version(__package__)


def bytes_or_none(s):
    return s.encode("utf-8") if s else None


class TGuy:
    libtguy_version = tguy_version

    def __init__(self, elements: Union[str, Sequence[str]], spacing: int = 4, sprite_trash_can: Optional[str] = None,
                 sprite_right: Optional[str] = None, sprite_left: Optional[str] = None,
                 sprite_space: Optional[str] = None, skip_space_elements=False):
        if isinstance(elements, str):
            elements = elements.encode("utf-8")
            constructor = tguy_from_utf8_ex
        else:
            cstr_arr_t = (c_char_p * len(elements))
            elements = cstr_arr_t(*(el.encode("utf-8") for el in elements))
            constructor = tguy_from_cstr_arr_ex

        tguy_obj = constructor(elements, len(elements), spacing, bytes_or_none(sprite_space), -1,
                               bytes_or_none(sprite_right), -1, bytes_or_none(sprite_left), -1,
                               bytes_or_none(sprite_trash_can), -1)
        if not tguy_obj:
            raise MemoryError

        weakref.finalize(self, tguy_free, tguy_obj)

        self._tguy_obj: TrashGuyStateP = tguy_obj
        self.max_frames = tguy_get_frames_count(self._tguy_obj)
        self.first_element_frames_count = (spacing + 1) * 2
        arr = self.get_arr()
        self.el_arr = [el[0] for el in arr[2 + spacing:]]
        self.skip_spaces = skip_space_elements

    def set_frame(self, i: int):
        if not (0 <= i < self.max_frames):
            raise IndexError(f"Bad index value: {i}")
        tguy_set_frame(self._tguy_obj, i)

    def get_frames_count(self) -> int:
        return self.max_frames

    def get_first_frame_for_element(self, element_index: int) -> int:
        return element_index * (element_index + self.first_element_frames_count - 1)

    def get_arr(self) -> list[tuple[str, int]]:
        res = []
        r = tguy_get_arr(self._tguy_obj, None)
        i = 0
        while r[i].str:
            res.append(
                (string_at(r[i].str, r[i].len).decode("utf-8"),
                 r[i].len)
            )
            i += 1
        return res

    def __str__(self):
        return tguy_get_string(self._tguy_obj, None).decode("utf-8")

    def __iter__(self):
        i = 0
        while i < self.max_frames:
            self.set_frame(i)
            if self.skip_spaces:
                c_el_index = c_uint(0)
                tguy_get_frame_state(self._tguy_obj, None, None, None, pointer(c_el_index))
                el_index = c_el_index.value
                if el_index < len(self.el_arr) and self.el_arr[el_index].isspace():
                    i = tguy_set_pos(self._tguy_obj, 1, 1, el_index + 1)
                    continue
            i += 1
            yield str(self)

    def __getitem__(self, item):
        self.set_frame(int(item))
        return str(self)
