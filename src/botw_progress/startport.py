"""Which port the app serves on.

It tries its usual ten ports (8788-8797). Windows can reserve whole ranges of ports for Hyper-V, WSL or Docker
(`netsh interface ipv4 show excludedportrange protocol=tcp`), picked again at each start of Windows, and some days
that covers all ten: then the app takes any port Windows has free and keeps it in port.txt, so it uses that one
again next time and a second launch still finds the running app there.
"""

from pathlib import Path

ANY = 0  # let Windows pick a free port


def candidates(first, saved, count=10):
    """The ports to try, in order: the usual ones, the one kept from last time, then any free one."""
    ports = list(range(first, first + count))
    if saved and saved not in ports:
        ports.append(saved)
    return [*ports, ANY]


def read_saved(path):
    try:
        port = int(Path(path).read_text(encoding='utf-8').strip())
    except OSError, ValueError:
        return None
    return port if 0 < port < 65536 else None


def remember(path, port, usual):
    """Keep a port outside the usual ones for next time; forget it when a usual one worked again."""
    path = Path(path)
    if port in usual:
        path.unlink(missing_ok=True)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(str(port), encoding='utf-8')


def open_server(ports, running, bind):
    """('running', port, None) when the app already runs on one of the ports (checked in order, before binding
    it), ('bound', port, server) for the first that binds, None when none does."""
    for port in ports:
        if port != ANY and running(port):
            return 'running', port, None
        try:
            srv = bind(port)
        except OSError:
            continue
        return 'bound', srv.server_address[1], srv
    return None
