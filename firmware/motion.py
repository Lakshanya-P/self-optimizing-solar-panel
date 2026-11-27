# motion.py — FUNCTION MovePanel


def move_panel(angle, state):
    """
    1. Set the TPS22917 enable pin HIGH (servos on)
    2. Move pan and tilt servos to the target angle
    3. Wait for them to settle
    4. Set the enable pin LOW (servos off)
    5. Record the new angle in state
    """
    # TODO
    raise NotImplementedError
