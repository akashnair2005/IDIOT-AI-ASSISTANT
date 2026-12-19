import unittest
from unittest.mock import Mock, patch

from assistant import speech_to_text


class SpeechToTextTests(unittest.TestCase):
    def test_listen_silently_returns_empty_on_unknown_audio(self):
        class FakeUnknownValueError(Exception):
            pass

        mock_sr = Mock()
        mock_sr.UnknownValueError = FakeUnknownValueError
        mock_sr.Microphone.return_value.__enter__ = Mock()
        mock_recognizer = Mock()
        mock_recognizer.recognize_google.side_effect = FakeUnknownValueError()
        mock_sr.Recognizer.return_value = mock_recognizer

        with patch("assistant.speech_to_text.sr", mock_sr), \
             patch("builtins.print") as mock_print:
            result = speech_to_text.listen()

        self.assertEqual(result, "")
        mock_print.assert_not_called()


if __name__ == "__main__":
    unittest.main()
