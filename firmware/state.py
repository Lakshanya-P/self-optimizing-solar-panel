# state.py — remembers values across deep sleep.
# Hint: alarm.sleep_memory survives deep sleep; microcontroller.nvm survives power loss.


def load_state():
    """Return a dict like {"pan": 90, "tilt": 0, "tracking": True, "last_sync": 0}."""
    # TODO
    raise NotImplementedError


def save_state(state):
    """Write the state dict so the next wake can read it."""
    # TODO
    raise NotImplementedError
