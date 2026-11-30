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
