"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Loot ESP': 'Loot ESP for Arena Breakout Infinite. Mark zu84.',
    'Extract Radar': 'Preset Extract Radar on the Arena Breakout Infinite page. Mark 8ym2.',
    'Aimbot xb3': 'Arena Breakout Infinite entry called Aimbot xb3.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# g9ts-d509
