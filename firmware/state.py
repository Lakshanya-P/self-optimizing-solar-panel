# state.py: remembers values across deep sleep (Load/Save SavedState).
# alarm.sleep_memory survives deep sleep but is cleared if power is lost,
# so a fresh start falls back to the defaults below.

import struct
import config

try:
    import alarm
    _memory = alarm.sleep_memory
except ImportError:          # running on a PC for tests
    _memory = bytearray(16)

_FORMAT = "<BBBBI"           # magic, pan, tilt, tracking, last_sync
_SIZE = struct.calcsize(_FORMAT)
_MAGIC = 0xA5


def _defaults():
    return {
        "pan": config.PAN_CENTER,
        "tilt": config.TILT_FLAT,
        "tracking": True,
        "last_sync": 0,
    }


def load_state():
    """Return the saved state, or defaults after a power loss."""
    try:
        magic, pan, tilt, tracking, last_sync = struct.unpack(
            _FORMAT, bytes(_memory[0:_SIZE])
        )
    except Exception:
        return _defaults()
    if magic != _MAGIC:
        return _defaults()
    return {"pan": pan, "tilt": tilt, "tracking": bool(tracking), "last_sync": last_sync}


def save_state(state):
    """Write the state so the next wake can read it."""
    _memory[0:_SIZE] = struct.pack(
        _FORMAT,
        _MAGIC,
        int(state["pan"]),
        int(state["tilt"]),
        1 if state["tracking"] else 0,
        int(state["last_sync"]) & 0xFFFFFFFF,
    )
