import io
import sys
import unittest
import zipfile
from unittest.mock import patch

sys.path.insert(0, 'scripts')
import italy


class ItalyDataTests(unittest.TestCase):
    def test_primary_lotto_archive_is_parsed_by_wheel(self):
        lines = []
        for wheel_index, wheel in enumerate(italy.LOTTO_WHEELS):
            base = wheel_index * 5
            numbers = [str(base + i + 1) for i in range(5)]
            lines.append('\t'.join(['2026/12/23', wheel, *numbers]))

        archive = io.BytesIO()
        with zipfile.ZipFile(archive, 'w') as z:
            z.writestr('storico.txt', '\n'.join(lines))

        with patch.object(italy, 'get', return_value=archive.getvalue()):
            draws = italy.from_lotto_primary()

        self.assertEqual(len(draws), 1)
        day, numbers = draws[0]
        self.assertEqual(day, '23/12/2026')
        self.assertEqual(numbers, list(range(1, 56)))


if __name__ == '__main__':
    unittest.main()
