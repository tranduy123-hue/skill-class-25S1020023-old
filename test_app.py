import unittest
from copy import deepcopy
from unittest.mock import patch

import app


class TestLop(unittest.TestCase):
    def setUp(self):
        data = patch.object(app, "lop", deepcopy(app.lop))
        data.start()
        self.addCleanup(data.stop)

    def test_dang_ky(self):
        self.assertIs(app.dang_ky("L99", "SV1"), False)
        self.assertIs(app.dang_ky("L01", "SV1"), True)
        self.assertIs(app.dang_ky("L01", "SV1"), False)
        self.assertIs(app.dang_ky("L01", "SV2"), True)
        self.assertIs(app.dang_ky("L01", "SV3"), False)
        self.assertEqual(app.lop[0]["ds_sv"], ["SV1", "SV2"])

    @patch("builtins.print")
    def test_xem_lop(self, output):
        self.assertEqual(app.xem_lop(), 0)
        output.reset_mock()
        app.dang_ky("L01", "SV1")
        app.dang_ky("L02", "SV1")
        self.assertEqual(app.xem_lop(), 80000)
        self.assertEqual(output.call_count, 3)
        for item, count in zip(app.lop, [1, 1, 0]):
            output.assert_any_call(
                f"{item['ma']} - {item['ten']}: {count}/{item['si_so']}"
            )

    def test_chuyen_lop(self):
        app.dang_ky("L01", "SV1")
        app.dang_ky("L02", "SV2")
        self.assertIs(app.chuyen_lop("SV1", "L01", "L02"), True)
        self.assertEqual(app.lop[0]["ds_sv"], [])
        self.assertEqual(app.lop[1]["ds_sv"], ["SV2", "SV1"])

    def test_tu_choi_chuyen_lop(self):
        app.lop[0]["ds_sv"] = ["SV1"]
        app.lop[1]["ds_sv"] = ["SV1"]
        app.lop[2]["ds_sv"] = ["SV2", "SV3"]
        before = deepcopy(app.lop)
        for sv, old, new in [
            ("SV2", "L99", "L02"),
            ("SV1", "L01", "L99"),
            ("SV2", "L01", "L02"),
            ("SV1", "L01", "L03"),
            ("SV1", "L01", "L02"),
            ("SV1", "L01", "L01"),
        ]:
            with self.subTest(sv=sv, old=old, new=new):
                self.assertIs(app.chuyen_lop(sv, old, new), False)
                self.assertEqual(app.lop, before)
