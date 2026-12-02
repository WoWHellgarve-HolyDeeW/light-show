import io
import struct
import unittest

from validator import ValidationError, validate


class FrameDataTests(unittest.TestCase):
    def sequence(self, payload):
        header = bytearray(32)
        struct.pack_into("<4sHBB", header, 0, b"PSEQ", len(header), 0, 2)
        struct.pack_into("<HII", header, 8, 32, 48, 2)
        header[18] = 20
        return io.BytesIO(header + payload)

    def test_complete_frame_data(self):
        self.assertEqual(validate(self.sequence(bytes(96))).frame_count, 2)

    def test_partial_last_frame(self):
        with self.assertRaises(ValidationError):
            validate(self.sequence(bytes(95)))

    def test_missing_header_data(self):
        with self.assertRaises(ValidationError):
            validate(io.BytesIO(b"PSEQ"))
