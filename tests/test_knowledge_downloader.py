import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from types import SimpleNamespace
from pathlib import Path
from unittest.mock import MagicMock, patch

import knowledge_downloader as downloader


class KnowledgeDownloaderSecurityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root_patch = patch.object(downloader, "ROOT", Path(self.temp.name))
        self.root_patch.start()
        self.base_patch = patch.object(downloader, "BASE", Path(self.temp.name) / "base")
        self.base_patch.start()

    def tearDown(self):
        self.base_patch.stop()
        self.root_patch.stop()
        self.temp.cleanup()

    def item(self, **overrides):
        item = {
            "id": "docs-example",
            "url": "https://docs.example.org/file.txt",
            "folder": "docs",
            "filename": "file.txt",
            "max_bytes": 1024,
            "verified_for_download": True,
        }
        item.update(overrides)
        return item

    @patch.object(downloader.socket, "getaddrinfo")
    def test_rejects_plain_http(self, resolver):
        with self.assertRaises(ValueError):
            downloader._validate_public_https("http://docs.example.org/file")
        resolver.assert_not_called()

    @patch.object(downloader.socket, "getaddrinfo")
    def test_rejects_loopback_and_private_addresses(self, resolver):
        resolver.return_value = [(None, None, None, None, ("127.0.0.1", 443))]
        with self.assertRaises(ValueError):
            downloader._validate_public_https("https://docs.example.org/file")

    @patch.object(downloader.socket, "getaddrinfo")
    def test_rejects_redirect_to_another_host(self, resolver):
        resolver.return_value = [(None, None, None, None, ("93.184.216.34", 443))]
        with self.assertRaises(ValueError):
            downloader._validate_public_https(
                "https://attacker.example/file",
                expected_host="docs.example.org",
            )

    def test_load_json_rejects_symlink_catalog(self):
        target = Path(self.temp.name) / "source.json"
        target.write_text('{"trusted":true}', encoding="utf-8")
        os.chmod(target, 0o600)
        link = Path(self.temp.name) / "linked.json"
        link.symlink_to(target)
        with self.assertRaises(ValueError):
            downloader.load_json(link, {})

    def test_manifest_lock_rejects_symlink(self):
        manifest = Path(self.temp.name) / "manifest.json"
        lock = manifest.with_suffix(manifest.suffix + ".lock")
        target = Path(self.temp.name) / "unrelated.txt"
        target.write_text("not a lock", encoding="utf-8")
        os.chmod(target, 0o600)
        lock.symlink_to(target)
        with patch.object(downloader, "MANIFEST", manifest):
            with self.assertRaises(RuntimeError):
                downloader.main(["--dry-run"])

    def test_rejects_path_traversal(self):
        with self.assertRaises(ValueError):
            downloader._safe_destination(self.item(folder="../outside"))
        with self.assertRaises(ValueError):
            downloader._safe_destination(self.item(filename="../outside.txt"))

    def test_rejects_symlink_destination(self):
        base = downloader.BASE
        base.mkdir(parents=True)
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        (base / "docs").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            downloader._safe_destination(self.item())

    @patch.object(downloader.socket, "getaddrinfo")
    @patch.object(downloader.requests, "Session")
    def test_download_uses_no_proxy_and_rejects_cross_host_redirect(self, session_factory, resolver):
        resolver.return_value = [(None, None, None, None, ("93.184.216.34", 443))]
        session = MagicMock()
        session.trust_env = True
        response = MagicMock()
        response.status_code = 302
        response.headers = {"Location": "https://other.example/file"}
        session.get.return_value = response
        session_factory.return_value = session

        with patch.dict(downloader.os.environ, {
            "CYBER_AI_KNOWLEDGE_EGRESS_PROXY": "http://127.0.0.1:8080"
        }):
            with self.assertRaises(ValueError):
                downloader.download(self.item(), {"resources": {}})
        self.assertFalse(session.trust_env)
        self.assertEqual(session.proxies, {"https": "http://127.0.0.1:8080"})
        session.get.assert_called_once()
        self.assertFalse(session.get.call_args.kwargs["allow_redirects"])

    @patch.object(downloader.socket, "getaddrinfo")
    def test_dry_run_does_not_create_file(self, resolver):
        resolver.return_value = [(None, None, None, None, ("93.184.216.34", 443))]
        manifest = {"resources": {}}
        result = downloader.download(self.item(), manifest, dry_run=True)
        self.assertEqual(result, "dry_run")
        self.assertFalse((downloader.BASE / "docs").exists())
        self.assertEqual(manifest["resources"], {})
        resolver.assert_not_called()



    @patch.object(downloader.requests, "Session")
    def test_real_download_fails_closed_without_explicit_egress_proxy(self, session_factory):
        with patch.dict(downloader.os.environ, {}, clear=True), \
             patch.object(downloader.socket, "getaddrinfo") as resolver:
            with self.assertRaisesRegex(ValueError, "CYBER_AI_KNOWLEDGE_EGRESS_PROXY"):
                downloader.download(self.item(), {"resources": {}})
        session_factory.assert_not_called()
        resolver.assert_not_called()

    def test_non_loopback_plain_http_proxy_is_rejected(self):
        with patch.dict(downloader.os.environ, {
            "CYBER_AI_KNOWLEDGE_EGRESS_PROXY": "http://proxy.example.org:8080"
        }):
            with self.assertRaisesRegex(ValueError, "solo se permite en loopback"):
                downloader._validated_egress_proxy()

    def test_https_egress_proxy_is_accepted(self):
        with patch.dict(downloader.os.environ, {
            "CYBER_AI_KNOWLEDGE_EGRESS_PROXY": "https://egress.example.org:8443"
        }):
            self.assertEqual(
                downloader._validated_egress_proxy(),
                "https://egress.example.org:8443",
            )


    def test_dry_run_redacts_signed_url_query_values(self):
        item = self.item(url=(
            "https://docs.example.org/file.pdf?"
            "X-Amz-Signature=signature-secret&token=query-token-secret"
        ))
        output = io.StringIO()
        with redirect_stdout(output):
            result = downloader.download(item, {"resources": {}}, dry_run=True)
        self.assertEqual(result, "dry_run")
        self.assertNotIn("signature-secret", output.getvalue())
        self.assertNotIn("query-token-secret", output.getvalue())
        self.assertIn("X-Amz-Signature=[REDACTED]", output.getvalue())

    def test_save_json_redacts_signed_urls_and_error_messages(self):
        path = Path(self.temp.name) / "manifest.json"
        signed_url = (
            "https://docs.example.org/file.pdf?"
            "X-Amz-Credential=credential-secret&X-Amz-Signature=signature-secret"
        )
        downloader.save_json(path, {
            "resources": {
                "docs-example": {
                    "url": signed_url,
                    "error": f"request failed for {signed_url}",
                }
            }
        })
        saved = path.read_text(encoding="utf-8")
        self.assertNotIn("credential-secret", saved)
        self.assertNotIn("signature-secret", saved)
        self.assertIn("X-Amz-Signature=[REDACTED]", saved)

    def test_run_rejects_unhashable_resource_ids_without_crashing(self):
        catalog = {
            "resources": [{"id": ["invalid"], "verified_for_download": True}]
        }
        manifest = {"resources": {}}
        args = SimpleNamespace(area=None, dry_run=True, retry_failed=False)
        with patch.object(
            downloader, "load_json", side_effect=[catalog, manifest]
        ):
            result = downloader._run(args)
        self.assertEqual(result, 1)

    @patch.object(downloader.socket, "getaddrinfo")
    @patch.object(downloader.requests, "Session")
    def test_successful_download_uses_private_directory_and_file(self, session_factory, resolver):
        resolver.return_value = [(None, None, None, None, ("93.184.216.34", 443))]
        session = MagicMock()
        response = MagicMock()
        response.status_code = 200
        response.headers = {"Content-Type": "text/plain"}
        response.iter_content.return_value = [b"verified-content-" * 10]
        session.get.return_value = response
        session_factory.return_value = session
        manifest = {"resources": {}}

        with patch.dict(downloader.os.environ, {
            "CYBER_AI_KNOWLEDGE_EGRESS_PROXY": "http://127.0.0.1:8080"
        }):
            result = downloader.download(self.item(), manifest)

        destination = downloader.BASE / "docs" / "file.txt"
        self.assertEqual(result, "downloaded")
        self.assertEqual(destination.read_bytes(), b"verified-content-" * 10)
        if os.name == "posix":
            self.assertEqual(destination.stat().st_mode & 0o777, 0o600)
            self.assertEqual(destination.parent.stat().st_mode & 0o777, 0o700)
        self.assertEqual(manifest["resources"]["docs-example"]["status"], "downloaded")
        session.close.assert_called_once()
        response.close.assert_called_once()

if __name__ == "__main__":
    unittest.main()
