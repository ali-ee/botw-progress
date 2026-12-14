"""This fork's optional local files, kept next to the app's data (the repository folder when running from source,
the app's data folder for the exe) and never committed: their text and positions belong to a guide or an online
map, not to the game files.

- korok_hints.json: {Korok save flag: {"hint": text}} (or flag: text), a guide's hint per Korok.
- online-map.json: an online map's marker export; its `korokTypes` and `korok` rows give each Korok a precise puzzle
  type (33 kinds) instead of the app's own guess from the game files.
- online-map-ext.json: the same map's second export; its `questMain` / `questSide` / `questShrine` rows put each
  quest's start where the quest giver stands.

Without them the app works as upstream's: everything here is skipped.
"""

import json
import re
from dataclasses import dataclass
from pathlib import Path

KOROK_HINTS = 'korok_hints.json'
ONLINE_MAP = 'online-map.json'
ONLINE_MAP_EXT = 'online-map-ext.json'
QUEST_ROWS = ('questMain', 'questSide', 'questShrine')
KOROK_MATCH_M = 15  # an online map's Korok within this of the game's is the same Korok
GIVER_NEAR_M = 25  # a placed character within this of the map's spot gives the height


def read_json(path):
    """The file's JSON; None when there is none or it can't be read."""
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except OSError, ValueError:
        return None


@dataclass
class LocalFiles:
    hints: dict | None
    online_map: dict | None
    online_map_ext: dict | None


def load(data_dir):
    d = Path(data_dir)
    return LocalFiles(read_json(d / KOROK_HINTS), read_json(d / ONLINE_MAP), read_json(d / ONLINE_MAP_EXT))


def korok_hints(raw, crc):
    """{Korok flag hash: hint} from korok_hints.json's {flag: {"hint": text} or text}."""
    if not isinstance(raw, dict):
        return {}
    out = {}
    for flag, v in raw.items():
        text = v.get('hint') if isinstance(v, dict) else v
        h = crc(flag)
        if isinstance(text, str) and text.strip() and h is not None:
            out[h] = text.strip()
    return out


def apply_korok_hints(koroks, hints):
    """Put each hint on its Korok as `guide`. Returns how many got one."""
    n = 0
    for o in koroks:
        text = hints.get(o.get('completion_hash'))
        if text:
            o['guide'] = text
            n += 1
    return n


def korok_types(koroks, mk, max_dist=KOROK_MATCH_M):
    """Replace each Korok's type with the online map's (rows [x, z, id, type index, ...]) when it has one within
    max_dist. Returns how many it typed."""
    if not isinstance(mk, dict):
        return 0
    types = mk.get('korokTypes') or []
    rows = mk.get('korok')
    if not isinstance(rows, list):
        return 0
    rows = [r for r in rows if isinstance(r, list) and len(r) >= 4 and isinstance(r[3], int) and 0 <= r[3] < len(types)]
    n = 0
    for o in koroks:
        p = o['position']
        best = min(rows, key=lambda r: (r[0] - p['x']) ** 2 + (r[1] - p['z']) ** 2, default=None)
        if best and (best[0] - p['x']) ** 2 + (best[1] - p['z']) ** 2 <= max_dist**2:
            o['type'] = types[best[3]]
            n += 1
    return n


def norm(name):
    """A quest name to match on: lower case, without '(Quest)', words only."""
    return re.sub(r'[^a-z0-9]+', ' ', re.sub(r'\s*\(quest\)\s*$', '', name.lower())).strip()


class Heights:
    """The height of the ground near an x, z (the online map has only x and z): the nearest placed actor's."""

    def __init__(self, objs, cell=64):
        self.cell, self.grid = cell, {}
        for o in objs:
            t = o.get('Translate')
            if t is not None:
                self.grid.setdefault((int(t[0] // cell), int(t[2] // cell)), []).append(t)

    def y(self, x, z):
        cx, cz = int(x // self.cell), int(z // self.cell)
        near = [t for dx in (-1, 0, 1) for dz in (-1, 0, 1) for t in self.grid.get((cx + dx, cz + dz), ())]
        if not near:
            return None
        return min(near, key=lambda t: (t[0] - x) ** 2 + (t[2] - z) ** 2)[1]


def _quest_rows(ext):
    strings = ext.get('strings') or []
    for r in ext.get('rows') or []:
        if isinstance(r, list) and len(r) >= 5 and r[3] in QUEST_ROWS and isinstance(r[4], int) and r[4] < len(strings):
            yield r[0], r[1], strings[r[4]]


def giver_spots(ext, objs, where):
    """{normalized English quest name: [x, y, z]} from online-map-ext.json. The height is a placed character's
    (`where`: {actor: [[x, y, z], ...]}) when one stands near, else the nearest placed actor's."""
    if not isinstance(ext, dict):
        return {}
    heights = Heights(objs)
    npcs = [p for ps in where.values() for p in ps]
    out = {}
    for x, z, name in _quest_rows(ext):
        near = [p for p in npcs if (p[0] - x) ** 2 + (p[2] - z) ** 2 < GIVER_NEAR_M**2]
        y = min(near, key=lambda p: (p[0] - x) ** 2 + (p[2] - z) ** 2)[1] if near else heights.y(x, z)
        if y is not None:
            out.setdefault(norm(name), [round(x, 1), round(y, 1), round(z, 1)])
    return out


def apply_to_map(data, data_dir, crc):
    """Korok types and hints from the local files onto the built map data. Returns the counts."""
    files = load(data_dir)
    types = korok_types(data['koroks'], files.online_map)
    hints = apply_korok_hints(data['koroks'], korok_hints(files.hints, crc))
    return {'hints': hints, 'types': types}
