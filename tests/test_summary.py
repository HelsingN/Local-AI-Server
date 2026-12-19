import io
import unittest

from benchmarks.summarize import FIELDS, summarize


def fixture():
    rows = [",".join(FIELDS)]
    for drive in ("t9", "nvme"):
        for phase in ("cold", "warm"):
            for i in (1, 3, 2):
                rows.append(f"demo,{drive},{phase},{i},2,1,20,{i},12,0")
    return rows


class SummaryTests(unittest.TestCase):
    def test_groups(self):
        results = summarize(io.StringIO("\n".join(fixture())))
        self.assertEqual(len(results), 4)
        self.assertEqual(results[0], ["demo", "nvme", "cold", 3, 2, 1, 20, 2, 12, 0, 1, 3])

    def test_invalid(self):
        rows = fixture()
        for case in (rows[:1], rows[:-1], rows + rows[-1:], rows[1:],
                     [s.replace(",12,", ",nan,") for s in rows],
                     [s.replace(",12,", ",-1,") for s in rows]):
            with self.subTest(case=case), self.assertRaises(ValueError):
                summarize(io.StringIO("\n".join(case)))
