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
