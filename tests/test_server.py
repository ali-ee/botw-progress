import pytest

from botw_progress.server import State


class RecordingState(State):
    """A State without its constructor (which reads the config and the built data) that records setup, not runs it."""

    def __init__(self, install, ready):
        self.install = install
        self.is_ready = ready
        self.started = []

    def ready(self):
        return self.is_ready

    def start_setup(self, folder):
        self.started.append(folder)
        return {'path': folder}


def test_rebuild_runs_setup_again_with_the_folder_already_set_up():
    state = RecordingState({'path': '/games/savagewind', 'game': True}, ready=True)

    state.rebuild()

    assert state.started == ['/games/savagewind']


@pytest.mark.parametrize(('install', 'ready'), [(None, False), ({'path': '/games/savagewind'}, False)])
def test_rebuild_before_setup_is_refused(install, ready):
    state = RecordingState(install, ready)

    with pytest.raises(ValueError, match='Set up the app first'):
        state.rebuild()
    assert state.started == []
