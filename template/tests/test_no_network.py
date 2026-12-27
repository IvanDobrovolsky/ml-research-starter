"""The network block of conftest.py: remote hosts are refused, while loopback and asyncio still work."""

import asyncio
import socket

import pytest


def connect_ex_remote():
    with socket.socket() as sock:
        sock.connect_ex(("192.0.2.1", 80))


@pytest.mark.parametrize(
    "reach",
    [
        lambda: socket.getaddrinfo("example.org", 443),
        lambda: socket.create_connection(("192.0.2.1", 80), timeout=1),
        connect_ex_remote,
        lambda: asyncio.run(asyncio.open_connection("192.0.2.1", 80)),
    ],
)
def test_remote_hosts_are_refused(reach):
    with pytest.raises(AssertionError, match="a test tried to reach"):
        reach()


def test_loopback_and_asyncio_work():
    with socket.socket() as server, socket.socket() as client:
        server.bind(("127.0.0.1", 0))
        server.listen()
        client.connect(server.getsockname())
    asyncio.run(asyncio.sleep(0))
