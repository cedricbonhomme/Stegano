#!/usr/bin/env python

# Stegano - Stegano is a pure Python steganography module.
# Copyright (C) 2010-2027  Cédric Bonhomme - https://www.cedricbonhomme.org
#
# For more information : https://sr.ht/~cedric/stegano
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>

__author__ = "Cedric Bonhomme"
__version__ = "$Revision: 0.9.4 $"
__date__ = "$Date: 2019/06/06 $"
__revision__ = "$Date: 2019/06/06 $"
__license__ = "GPLv3"

import contextlib
import io
import os
import tempfile
import unittest
from unittest import mock

from PIL import Image, ImageChops

from stegano import lsb
from stegano.console import statistics as statistics_command
from stegano.steganalysis import parity, statistics


class TestSteganalysis(unittest.TestCase):
    def test_parity(self):
        """Test stegano.steganalysis.parity"""
        text_file_to_hide = "./tests/sample-files/lorem_ipsum.txt"
        with open(text_file_to_hide) as f:
            message = f.read()
        secret = lsb.hide("./tests/sample-files/Lenna.png", message)
        analysis = parity.steganalyse(secret)
        target = Image.open("./tests/expected-results/parity.png")
        diff = ImageChops.difference(target, analysis).getbbox()
        self.assertTrue(diff is None)

    def test_parity_rgba(self):
        """Test that stegano.steganalysis.parity works with RGBA images"""
        img = Image.open("./tests/sample-files/transparent.png")
        analysis = parity.steganalyse(img)
        target = Image.open("./tests/expected-results/parity_rgba.png")
        diff = ImageChops.difference(target, analysis).getbbox()
        self.assertTrue(diff is None)

    def test_statistics(self):
        """Test stegano.steganalysis.statistics"""
        image = Image.open("./tests/sample-files/Lenna.png")
        stats = str(statistics.steganalyse(image)) + "\n"
        file = open("./tests/expected-results/statistics")
        target = file.read()
        file.close()
        self.assertEqual(stats, target)

    def test_statistics_modes(self):
        """Test that stegano.steganalysis.statistics works with other modes than RGB"""
        rgba = Image.open("./tests/sample-files/transparent.png")
        grayscale = Image.open("./tests/sample-files/Lenna-grayscale.png")
        palette = rgba.convert("RGB").quantize(16)
        images = {
            "RGBA": rgba,
            "L": grayscale,
            "LA": grayscale.convert("LA"),
            "P": palette,
            "CMYK": rgba.convert("RGB").convert("CMYK"),
        }
        for mode, image in images.items():
            with self.subTest(mode=mode):
                self.assertEqual(image.mode, mode)
                self.assertEqual(
                    statistics.steganalyse(image),
                    statistics.steganalyse(image.convert("RGB")),
                )

    def test_statistics_command(self):
        """Test the output of the command stegano-steganalysis-statistics"""
        command = ["stegano-steganalysis-statistics"]
        command += ["-i", "./tests/sample-files/Lenna.png"]

        stdout = io.StringIO()
        with mock.patch("sys.argv", command), contextlib.redirect_stdout(stdout):
            statistics_command.main()
        self.assertIn("    58, 56, 54, 57, ", stdout.getvalue())
        self.assertIn("    224: 4327 pixels\n", stdout.getvalue())

        with tempfile.TemporaryDirectory() as directory:
            output_file = os.path.join(directory, "statistics.txt")
            with mock.patch("sys.argv", command + ["-o", output_file]):
                statistics_command.main()
            with open(output_file) as f:
                self.assertEqual(f.read(), stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
