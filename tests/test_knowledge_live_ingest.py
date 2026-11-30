import pytest

import knowledge_live_ingest as live


def valid_source():
    return {
        "id": "sample-001",
        "url": "https://docs.example.org/advisory.pdf",
        "allowed_hosts": ["docs.example.org"],
        "title": "Advisory",
        "publisher": "Publisher",
        "license": "CC BY 4.0",
        "license_url": "https://docs.example.org/license",
        "license_status": "verified",
        "validation_status": "verified",
        "validation_evidence": "Reviewed by curator on 2026-11-30",
        "expected_sha256": "a" * 64,
        "area_id": "foundations",
        "category": "cybersecurity:foundations",
    }


def test_source_catalog_requires_verified_license_and_validation():
    item = valid_source()
    assert live._validate_source(item).hostname == "docs.example.org"
    item["license_status"] = "pending"
    with pytest.raises(ValueError, match="licencia"):
        live._validate_source(item)


def test_source_catalog_requires_pinned_sha256():
    item = valid_source()
    item.pop("expected_sha256")
    with pytest.raises(ValueError, match="expected_sha256"):
        live._validate_source(item)


@pytest.mark.parametrize("url", [
    "http://docs.example.org/advisory.pdf",
    "https://localhost/advisory.pdf",
    "https://127.0.0.1/advisory.pdf",
    "https://docs.example.org:8443/advisory.pdf",
])
def test_source_catalog_rejects_unsafe_urls(url):
    item = valid_source()
    item["url"] = url
    with pytest.raises(ValueError):
        live._validate_source(item)


def test_source_catalog_requires_exact_host_allowlist():
    item = valid_source()
    item["url"] = "https://evil.example/advisory.pdf"
    with pytest.raises(ValueError, match="allowlist"):
        live._validate_source(item)



def _dns_record(address):
    import socket
    family = socket.AF_INET6 if ":" in address else socket.AF_INET
    sockaddr = (address, 443, 0, 0) if family == socket.AF_INET6 else (address, 443)
    return (family, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", sockaddr)


@pytest.mark.parametrize("address", [
    "127.0.0.1",
    "10.0.0.8",
    "169.254.1.2",
    "192.168.1.10",
    "224.0.0.1",
    "0.0.0.0",
    "::1",
    "fc00::1",
    "fe80::1",
    "ff02::1",
    "::ffff:127.0.0.1",
])
def test_dns_resolution_rejects_non_public_addresses(monkeypatch, address):
    import socket

    monkeypatch.setattr(socket, "getaddrinfo", lambda *args, **kwargs: [_dns_record(address)])
    with pytest.raises(ValueError, match="no pública"):
        live._resolve_public_addresses("docs.example.org")


def test_dns_resolution_pins_only_public_addresses(monkeypatch):
    import socket

    monkeypatch.setattr(
        socket, "getaddrinfo",
        lambda *args, **kwargs: [
            _dns_record("93.184.216.34"),
            _dns_record("2606:2800:220:1:248:1893:25c8:1946"),
        ],
    )
    assert live._resolve_public_addresses("docs.example.org") == (
        "93.184.216.34",
        "2606:2800:220:1:248:1893:25c8:1946",
    )


def test_download_fails_closed_without_proxy_by_default(monkeypatch, tmp_path):
    from urllib.parse import urlsplit

    monkeypatch.delenv("CYBER_AI_KNOWLEDGE_EGRESS_MODE", raising=False)
    monkeypatch.delenv("CYBER_AI_KNOWLEDGE_EGRESS_PROXY", raising=False)
    with pytest.raises(RuntimeError, match="CYBER_AI_KNOWLEDGE_EGRESS_PROXY"):
        live._download(valid_source(), urlsplit(valid_source()["url"]),
                       tmp_path / "download.pdf", 1024)


def test_direct_egress_requires_explicit_opt_in(monkeypatch, tmp_path):
    from urllib.parse import urlsplit

    monkeypatch.setenv("CYBER_AI_KNOWLEDGE_EGRESS_MODE", "direct")
    monkeypatch.delenv("CYBER_AI_KNOWLEDGE_ALLOW_DIRECT_EGRESS", raising=False)
    with pytest.raises(RuntimeError, match="ALLOW_DIRECT_EGRESS"):
        live._download(valid_source(), urlsplit(valid_source()["url"]),
                       tmp_path / "download.pdf", 1024)


def test_direct_egress_disables_environment_proxies_and_blocks_redirects(
    monkeypatch, tmp_path
):
    import hashlib
    import urllib.request
    from email.message import Message
    from urllib.parse import urlsplit

    payload = b"%PDF-1.4 test payload"
    item = valid_source()
    item["expected_sha256"] = hashlib.sha256(payload).hexdigest()
    monkeypatch.setenv("CYBER_AI_KNOWLEDGE_EGRESS_MODE", "direct")
    monkeypatch.setenv("CYBER_AI_KNOWLEDGE_ALLOW_DIRECT_EGRESS", "1")
    monkeypatch.setattr(live, "_resolve_public_addresses",
                        lambda host, port: ("93.184.216.34",))
    pinned_handler = object()
    monkeypatch.setattr(live, "_pinned_https_handler", lambda addresses: pinned_handler)

    class FakeResponse:
        status = 200
        headers = Message()

        def __init__(self):
            self.headers["Content-Type"] = "application/pdf"
            self.headers["Content-Length"] = str(len(payload))
            self.remaining = payload

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def geturl(self):
            return item["url"]

        def read(self, size):
            chunk, self.remaining = self.remaining[:size], self.remaining[size:]
            return chunk

    class FakeOpener:
        def open(self, request, timeout):
            assert timeout == 20
            return FakeResponse()

    captured = {}

    def fake_build_opener(*handlers):
        captured["handlers"] = handlers
        return FakeOpener()

    monkeypatch.setattr(urllib.request, "build_opener", fake_build_opener)
    destination = tmp_path / "download.pdf"
    digest, size, mime = live._download(
        item, urlsplit(item["url"]), destination, 1024
    )

    proxy_handlers = [
        handler for handler in captured["handlers"]
        if isinstance(handler, urllib.request.ProxyHandler)
    ]
    assert len(proxy_handlers) == 1
    assert proxy_handlers[0].proxies == {}
    assert pinned_handler in captured["handlers"]
    assert any(isinstance(handler, live.NoRedirect) for handler in captured["handlers"])
    assert digest == item["expected_sha256"]
    assert size == len(payload)
    assert mime == "application/pdf"
    assert destination.read_bytes() == payload
