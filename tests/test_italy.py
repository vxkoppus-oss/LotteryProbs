import io
import struct
import sys
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import italy


def dbf_bytes(records):
    fields = [
        (b'DATA', b'C', 8),
        (b'N1', b'I', 4),
        (b'N2', b'I', 4),
    ]
    field_area = 32 * len(fields) + 1
    header_size = 32 + field_area
    record_size = 1 + sum(length for _, _, length in fields)
    raw = bytearray(header_size + record_size * len(records) + 1)
    raw[0:4] = struct.pack('<I', len(records))
    raw[4:8] = struct.pack('<IHH', len(records), header_size, record_size)
    raw[8:10] = struct.pack('<H', header_size)
    raw[10:12] = struct.pack('<H', record_size)
    for i, (name, kind, length) in enumerate(fields):
        offset = 32 + i * 32
        raw[offset:offset + len(name)] = name
        raw[offset + 11] = kind[0]
        raw[offset + 16] = length
    raw[32 + len(fields) * 32] = 0x0D
    for i, (date_value, n1, n2) in enumerate(records):
        offset = header_size + i * record_size
        raw[offset] = 0x20
        cursor = offset + 1
        raw[cursor:cursor + 8] = date_value.encode('ascii')
        cursor += 8
        raw[cursor:cursor + 4] = struct.pack('<i', n1)
        cursor += 4
        raw[cursor:cursor + 4] = struct.pack('<i', n2)
    raw[-1] = 0x1A
    return bytes(raw)


class ItalyDbfTests(unittest.TestCase):
    def test_dbf_reads_integer_fields(self):
        records = list(italy.dbf(dbf_bytes([('20261224', 12, 34)])))
        self.assertEqual(records[0], [
            ('DATA', 'C', '20261224'),
            ('N1', 'I', '12'),
            ('N2', 'I', '34'),
        ])

    def test_from_dbf_uses_integer_draw_numbers(self):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, 'w') as z:
            z.writestr('draws.dbf', dbf_bytes([('20261224', 12, 34)]))

        original_get = italy.get
        italy.get = lambda url: archive.getvalue()
        try:
            rows = italy.from_dbf('lotto', 2)
        finally:
            italy.get = original_get

        self.assertEqual(rows, [('24/12/2026', [12, 34])])


if __name__ == '__main__':
    unittest.main()
