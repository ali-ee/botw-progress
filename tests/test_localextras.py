"""This fork's optional local files: Korok hints from a guide, an online map's Korok types and quest-giver spots.
Made-up data only."""

import json

from botw_progress import localextras as lx


def write(path, data):
    path.write_text(json.dumps(data), encoding='utf-8')
    return path


def test_read_json_missing_or_broken(tmp_path):
    assert lx.read_json(tmp_path / 'none.json') is None
    (tmp_path / 'bad.json').write_text('{', encoding='utf-8')
    assert lx.read_json(tmp_path / 'bad.json') is None


def test_korok_hints_by_flag_hash():
    raw = {'Flag_A': {'hint': '  Under the rock  '}, 'Flag_B': 'On the roof', 'Flag_C': {'hint': ' '}, 'Flag_D': 3}
    hashes = {'Flag_A': 1, 'Flag_B': 2, 'Flag_C': 3, 'Flag_D': 4}
    assert lx.korok_hints(raw, crc=hashes.get) == {1: 'Under the rock', 2: 'On the roof'}


def test_korok_hints_none():
    assert lx.korok_hints(None, crc=len) == {}
    assert lx.korok_hints([], crc=len) == {}


def test_apply_korok_hints():
    koroks = [{'completion_hash': 1}, {'completion_hash': 2}]
    assert lx.apply_korok_hints(koroks, {2: 'Look up'}) == 1
    assert koroks == [{'completion_hash': 1}, {'completion_hash': 2, 'guide': 'Look up'}]


def test_korok_types_nearest_within_distance():
    koroks = [
        {'position': {'x': 0, 'y': 0, 'z': 0}, 'type': 'Lift the rock'},
        {'position': {'x': 100, 'y': 0, 'z': 100}},
        {'position': {'x': 500, 'y': 0, 'z': 500}, 'type': 'Glowing light'},
    ]
    mk = {
        'korokTypes': ['Acorn in a Hole', 'Cube Puzzle'],
        'korok': [[3, 4, 'a', 0], [101, 99, 'b', 1], [9, 9, 'c', 7]],
    }
    assert lx.korok_types(koroks, mk, max_dist=15) == 2
    assert [k.get('type') for k in koroks] == ['Acorn in a Hole', 'Cube Puzzle', 'Glowing light']


def test_korok_types_no_file():
    koroks = [{'position': {'x': 0, 'y': 0, 'z': 0}}]
    assert lx.korok_types(koroks, None) == 0
    assert lx.korok_types(koroks, {'korokTypes': [], 'korok': 'x'}) == 0


def test_norm():
    assert lx.norm('The Weapon Connoisseur (Quest)') == 'the weapon connoisseur'
    assert lx.norm("Misko's  Treasure!") == 'misko s treasure'


def test_heights_nearest_placed_actor():
    h = lx.Heights([{'Translate': [0, 10, 0]}, {'Translate': [50, 20, 50]}, {}])
    assert h.y(45, 45) == 20
    assert h.y(5000, 5000) is None


def test_giver_spots_height_from_npc_then_ground():
    ext = {
        'strings': ['A Quest (Quest)', 'Other', 'Shrine One'],
        'rows': [
            [0, 0, 'id', 'questSide', 0],
            [300, 300, 'id', 'questMain', 1],
            [900, 900, 'id', 'questShrine', 2],  # no ground near: left out
            [5, 5, 'id', 'korok', 1],
            [1, 1, 'id', 'questSide', 99],
            'junk',
        ],
    }
    objs = [{'Translate': [301, 7, 301]}]
    where = {'Npc_A': [[3, 42, 4]]}
    spots = lx.giver_spots(ext, objs, where)
    assert spots == {'a quest': [0, 42, 0], 'other': [300, 7, 300]}


def test_giver_spots_none():
    assert lx.giver_spots(None, [], {}) == {}


def test_load_reads_the_data_folder(tmp_path):
    write(tmp_path / lx.KOROK_HINTS, {'F': 'x'})
    write(tmp_path / lx.ONLINE_MAP, {'korokTypes': []})
    files = lx.load(tmp_path)
    assert files.hints == {'F': 'x'}
    assert files.online_map == {'korokTypes': []}
    assert files.online_map_ext is None


def test_apply_to_map(tmp_path):
    write(tmp_path / lx.KOROK_HINTS, {'Flag_AB': 'Climb'})
    write(tmp_path / lx.ONLINE_MAP, {'korokTypes': ['Dive'], 'korok': [[0, 0, 'a', 0]]})
    data = {'koroks': [{'completion_hash': 7, 'position': {'x': 1, 'y': 0, 'z': 1}}]}
    out = lx.apply_to_map(data, tmp_path, crc=len)
    assert data['koroks'][0] == {
        'completion_hash': 7,
        'position': {'x': 1, 'y': 0, 'z': 1},
        'type': 'Dive',
        'guide': 'Climb',
    }
    assert out == {'hints': 1, 'types': 1}
