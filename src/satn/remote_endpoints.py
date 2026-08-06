"""Configuration and connection policy for outbound HTTPS endpoints."""

from __future__ import annotations

import ipaddress
import socket
import urllib.request
from http.client import HTTPSConnection
from typing import Any
from urllib.parse import urlsplit


def validate_configured_https_endpoint(value: str, *, field_name: str) -> str:
    """Accept a credential-free HTTPS endpoint that is not an unsafe IP literal."""
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError as error:
        raise ValueError(f"{field_name} must be a valid HTTPS endpoint") from error
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or parsed.username is not None
        or parsed.password is not None
        or parsed.fragment
        or port == 0
    ):
        raise ValueError(
            f"{field_name} must be an HTTPS endpoint without credentials or a fragment"
        )
    hostname = parsed.hostname.rstrip(".").lower()
    if hostname == "localhost":
        raise ValueError(f"{field_name} must not target localhost")
    try:
        address = ipaddress.ip_address(hostname)
    except ValueError:
        return value
    if (
        address.is_loopback
        or address.is_private
        or address.is_link_local
        or address.is_multicast
        or address.is_unspecified
        or address.is_reserved
    ):
        raise ValueError(f"{field_name} must not target a non-public IP address")
    return value


def _public_addresses(value: str, *, field_name: str) -> tuple[str, ...]:
    """Resolve an endpoint once and reject every non-public result."""

    parsed = urlsplit(validate_configured_https_endpoint(value, field_name=field_name))
    assert parsed.hostname is not None
    try:
        resolved = socket.getaddrinfo(
            parsed.hostname,
            parsed.port or 443,
            type=socket.SOCK_STREAM,
        )
    except socket.gaierror as error:
        raise ValueError(f"{field_name} hostname could not be resolved") from error
    addresses = tuple(sorted({entry[4][0] for entry in resolved}))
    if not addresses:
        raise ValueError(f"{field_name} hostname resolved to no addresses")
    if any(not ipaddress.ip_address(address).is_global for address in addresses):
        raise ValueError(f"{field_name} hostname resolved to a non-public IP address")
    return addresses


class _PinnedHTTPSConnection(HTTPSConnection):
    """Connect to prevalidated addresses while retaining hostname TLS checks."""

    def __init__(self, host: str, *, addresses: tuple[str, ...], **kwargs: Any) -> None:
        super().__init__(host, **kwargs)
        self._addresses = addresses

    def connect(self) -> None:
        last_error: OSError | None = None
        for address in self._addresses:
            try:
                self.sock = socket.create_connection(
                    (address, self.port),
                    self.timeout,
                    self.source_address,
                )
                break
            except OSError as error:
                last_error = error
        else:
            assert last_error is not None
            raise last_error
        assert self.sock is not None
        self.sock = self._context.wrap_socket(self.sock, server_hostname=self.host)


class _PinnedHTTPSHandler(urllib.request.HTTPSHandler):
    def __init__(self, addresses: tuple[str, ...]) -> None:
        super().__init__()
        self._addresses = addresses

    def https_open(self, request: urllib.request.Request) -> Any:
        return self.do_open(
            lambda host, **kwargs: _PinnedHTTPSConnection(
                host,
                addresses=self._addresses,
                **kwargs,
            ),
            request,
        )


class _RejectRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(
        self,
        request: urllib.request.Request,
        file_pointer: Any,
        code: int,
        message: str,
        headers: Any,
        new_url: str,
    ) -> None:
        raise ValueError(
            "outbound HTTPS redirects are disabled; configure the final endpoint explicitly"
        )


def open_public_https_endpoint(request: urllib.request.Request, timeout: int) -> Any:
    """Open one public HTTPS URL without redirects or a second DNS resolution.

    The connection is made directly to an address validated as globally
    routable, while TLS still authenticates the configured hostname. Disabling
    redirects prevents an approved origin from forwarding the request to a
    private service or a different trust boundary.
    """

    addresses = _public_addresses(request.full_url, field_name="outbound HTTPS endpoint")
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _PinnedHTTPSHandler(addresses),
        _RejectRedirects(),
    )
    return opener.open(request, timeout=timeout)
