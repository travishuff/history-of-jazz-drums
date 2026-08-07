import tempfile
import unittest
import urllib.error
from contextlib import ExitStack
from email.message import Message
from pathlib import Path
from unittest.mock import patch

from scripts import downloader


class FakeResponse:
    def __init__(
        self,
        body: bytes,
        content_type: str = "audio/mpeg",
        content_length: int | None = None,
    ):
        self.body = body
        self.headers = Message()
        self.headers["Content-Type"] = content_type
        self.headers["Content-Length"] = str(
            len(body) if content_length is None else content_length
        )

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size: int = -1):
        if size == -1:
            body, self.body = self.body, b""
            return body
        body, self.body = self.body[:size], self.body[size:]
        return body


def track(filename: str = "test.mpga"):
    return {
        "index": 1,
        "title": "Test",
        "url": "https://example.test/test.mp3",
        "filename": filename,
    }


class DownloaderFailureTests(unittest.TestCase):
    def test_retries_transient_failure_without_real_sleep(self):
        payload = b"a" * downloader.MIN_AUDIO_BYTES
        with tempfile.TemporaryDirectory() as directory:
            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", Path(directory))
                )
                urlopen = stack.enter_context(
                    patch(
                        "urllib.request.urlopen",
                        side_effect=[
                            urllib.error.URLError("temporary"),
                            FakeResponse(payload),
                        ],
                    )
                )
                sleep = stack.enter_context(patch.object(downloader.time, "sleep"))
                result = downloader.download_track(track(), max_retries=2)
                downloaded = result.read_bytes()

        self.assertEqual(downloaded, payload)
        self.assertEqual(urlopen.call_count, 2)
        sleep.assert_called_once_with(3)

    def test_content_length_mismatch_is_rejected_and_part_is_cleaned(self):
        payload = b"a" * downloader.MIN_AUDIO_BYTES
        with tempfile.TemporaryDirectory() as directory:
            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", Path(directory))
                )
                stack.enter_context(
                    patch(
                        "urllib.request.urlopen",
                        return_value=FakeResponse(
                            payload, content_length=len(payload) + 10
                        ),
                    )
                )
                with self.assertRaisesRegex(RuntimeError, "Failed to download"):
                    downloader.download_track(track(), max_retries=1)
                self.assertFalse((Path(directory) / "test.mpga").exists())
                self.assertFalse((Path(directory) / "test.mpga.part").exists())

    def test_undersized_response_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", Path(directory))
                )
                stack.enter_context(
                    patch(
                        "urllib.request.urlopen",
                        return_value=FakeResponse(b"too small"),
                    )
                )
                with self.assertRaisesRegex(RuntimeError, "Failed to download"):
                    downloader.download_track(track(), max_retries=1)
                self.assertFalse((Path(directory) / "test.mpga").exists())

    def test_html_response_masquerading_as_audio_is_rejected(self):
        payload = b"<html>not audio</html>" * downloader.MIN_AUDIO_BYTES
        with tempfile.TemporaryDirectory() as directory:
            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", Path(directory))
                )
                stack.enter_context(
                    patch(
                        "urllib.request.urlopen",
                        return_value=FakeResponse(payload, content_type="text/html"),
                    )
                )
                with self.assertRaisesRegex(
                    RuntimeError, "Failed to download"
                ) as raised:
                    downloader.download_track(track(), max_retries=1)
                self.assertIn("non-audio content type", str(raised.exception.__cause__))
                self.assertFalse((Path(directory) / "test.mpga").exists())

    def test_final_network_failure_removes_stale_part_file(self):
        with tempfile.TemporaryDirectory() as directory:
            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", Path(directory))
                )
                stack.enter_context(
                    patch(
                        "urllib.request.urlopen",
                        side_effect=urllib.error.URLError("offline"),
                    )
                )
                stale_part = Path(directory) / "test.mpga.part"
                stale_part.write_bytes(b"partial")

                with self.assertRaisesRegex(RuntimeError, "Failed to download"):
                    downloader.download_track(track(), max_retries=1)
                self.assertFalse(stale_part.exists())

    def test_failed_forced_refresh_preserves_existing_download(self):
        existing = b"original" * downloader.MIN_AUDIO_BYTES
        with tempfile.TemporaryDirectory() as directory:
            with ExitStack() as stack:
                stack.enter_context(
                    patch.object(downloader, "DOWNLOAD_DIR", Path(directory))
                )
                stack.enter_context(
                    patch(
                        "urllib.request.urlopen",
                        side_effect=urllib.error.URLError("offline"),
                    )
                )
                output = Path(directory) / "test.mpga"
                output.write_bytes(existing)

                with self.assertRaisesRegex(RuntimeError, "Failed to download"):
                    downloader.download_track(track(), force=True, max_retries=1)
                self.assertEqual(output.read_bytes(), existing)


if __name__ == "__main__":
    unittest.main()
