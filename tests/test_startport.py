"""Which port the app serves on: its usual ten, else one Windows has free (kept for next time). Made-up ports."""

from botw_progress import startport


def test_candidates_usual_then_saved_then_any():
    assert startport.candidates(8788, None, count=3) == [8788, 8789, 8790, 0]
    assert startport.candidates(8788, 51234, count=2) == [8788, 8789, 51234, 0]
    assert startport.candidates(8788, 8789, count=2) == [8788, 8789, 0]


def test_saved_port_round_trip(tmp_path):
    f = tmp_path / 'port.txt'
    assert startport.read_saved(f) is None
    startport.remember(f, 51234, usual=range(8788, 8798))
    assert startport.read_saved(f) == 51234
    startport.remember(f, 8790, usual=range(8788, 8798))  # a usual port again: nothing to remember
    assert startport.read_saved(f) is None


def test_saved_port_bad_file(tmp_path):
    f = tmp_path / 'port.txt'
    for text in ('x', '0', '70000', ''):
        f.write_text(text, encoding='utf-8')
        assert startport.read_saved(f) is None


def test_open_server_finds_running_app():
    tried = []

    def bind(port):
        tried.append(port)
        raise OSError

    found = startport.open_server([8788, 8789, 0], running=lambda p: p == 8789, bind=bind)
    assert found == ('running', 8789, None)
    assert tried == [8788]


def test_open_server_falls_back_to_any_port():
    class Srv:
        server_address = ('127.0.0.1', 51234)

    def bind(port):
        if port:
            raise OSError('reserved')
        return Srv()

    kind, port, srv = startport.open_server([8788, 8789, 0], running=lambda p: False, bind=bind)
    assert (kind, port) == ('bound', 51234)
    assert isinstance(srv, Srv)


def test_open_server_nothing():
    def bind(port):
        raise OSError

    assert startport.open_server([8788, 0], running=lambda p: False, bind=bind) is None
