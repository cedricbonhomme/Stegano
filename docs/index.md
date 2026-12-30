---
title: Stegano
---

![Stegano: hide messages in images and audio files](_static/images/banner.svg)

[Stegano](https://sr.ht/~cedric/stegano) is a pure Python
[steganography](https://en.wikipedia.org/wiki/Steganography) module.

Steganography is the art and science of writing hidden messages in such a way
that no one, apart from the sender and intended recipient, suspects the
existence of the message, a form of security through obscurity.
Consequently, functions provided by Stegano only hide messages,
without encryption. Steganography is often used with cryptography.

Stegano implements these methods of hiding:

- using the red portion of a pixel to hide ASCII messages;
- using the [Least Significant Bit](https://en.wikipedia.org/wiki/Least_significant_bit) (LSB) technique;
- using the LSB technique with sets based on generators (Sieve for Eratosthenes, Fermat, Mersenne numbers, etc.);
- using the description field of the image (JPEG and TIFF);
- using histogram shifting, a *reversible* technique: the original image can be recovered exactly;
- using the LSB of the samples of an audio file (WAV).

Moreover some methods of [steganalysis](https://en.wikipedia.org/wiki/Steganalysis) are provided:

- steganalysis of LSB encoding in color images;
- statistical steganalysis.

You can also use Stegano through a [Web service](https://github.com/cedricbonhomme/stegano-web).
Not all functionalities of Stegano are covered.

# Requirements

- [Python](https://www.python.org) 3.11 or later;
- [Pillow](https://pypi.org/project/pillow/) 13;
- [piexif](https://pypi.org/project/piexif/);
- [opencv-python](https://pypi.org/project/opencv-python/);
- [crayons](https://pypi.org/project/crayons/).

# Tutorial

- [Installation](installation.md)
- [Using Stegano as a Python module](module.md)
- [Using Stegano in command line](software.md)
- [Steganalysis](steganalysis.md)
- [Limits and compatibility](limits.md)

You can have a look at the
[unit tests](https://git.sr.ht/~cedric/stegano/tree/master/item/tests).

# License

[Stegano](https://sr.ht/~cedric/stegano) is under GPL v3 license.

# Donation

If you wish and if you like Stegano, you can support its development:

[![Liberapay](https://img.shields.io/badge/Liberapay-donate-F6C915?logo=liberapay&logoColor=black)](https://liberapay.com/cedricbonhomme)
[![GitHub Sponsors](https://img.shields.io/github/sponsors/cedricbonhomme)](https://github.com/sponsors/cedricbonhomme)

…or with Bitcoin: `bc1q56u6sj7cvlwu58v5lemljcvkh7v2gc3tv8mj0e`

# Contact

- [ticket tracker](https://todo.sr.ht/~cedric/stegano), to report a bug;
- [my home page](https://www.cedricbonhomme.org).
