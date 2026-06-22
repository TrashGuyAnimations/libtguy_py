# libtguy_py

Modern Python bindings for [libtguy](https://github.com/Wirtos/libtguy) exposed as a single `TGuy` class.

## Install

```bash
pip install git+https://github.com/TrashGuyAnimations/libtguy_py
```

Platform wheels are intended for Windows, macOS, and Linux.

## Example

```python
from libtguy_py import TGuy

tg = TGuy("test")

for frame in tg:
    print(frame)
```