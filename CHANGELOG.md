## Release History

### 3.1.0 (unreleased)

- Security: Stegano now requires Pillow 13, which fixes many vulnerabilities in
  the decoding and the encoding of images.
- Python 3.11 or later is now required, as for Pillow 13.
- The project is now hosted on [SourceHut](https://sr.ht/~cedric/stegano), and
  its documentation on [man.sr.ht](https://man.sr.ht/~cedric/stegano/).
- Fixed the command `stegano-steganalysis-statistics`, which always crashed. It
  now displays the statistics, or writes them to a text file with `-o`.
- The steganalysis by statistics now also accepts grayscale images, and images
  with transparency or with a palette.


### 3.0.0 (2026-07-19)

- Fixed silent corruption of LSB messages containing Unicode code points
  above U+00FF (emoji, CJK, accented characters, etc.) with the UTF-8
  encoding: the message is now embedded as its encoded bytes instead of
  8-bit truncated code points
  ([~cedric/stegano#4](https://todo.sr.ht/~cedric/stegano/4)).
  Thanks to ~lechynte.
- **Breaking change**: the on-image LSB format changed. Images hidden with
  Stegano <= 2.5.0 can only be revealed by this version if they contain
  pure ASCII text with the UTF-8 encoding (that case is bit-identical).
  Non-ASCII UTF-8 messages and all UTF-32LE messages use a different bit
  layout and must be hidden again with the new version.
- Fixed the same Unicode corruption in the wav module: the message is now
  embedded as its encoded bytes, and the 8-bit length prefix stores the
  length of the message in bytes (up to 255) instead of characters.
- Fixed the wav module modifying the least significant bit of every *byte*
  of the frame data instead of every sample. On 16-bit PCM carriers this
  changed sample amplitudes by up to ±257 (clearly audible and trivially
  detectable); samples now change by at most ±1.
- **Breaking change**: because of the two fixes above, the wav bit layout
  changed as well. Messages hidden in WAV files with Stegano <= 2.5.0 can
  only be revealed by this version if the message is pure ASCII with the
  UTF-8 encoding *and* the carrier uses 8-bit samples; anything else must
  be hidden again with the new version.


### 2.5.0 (2026-07-10)

- Added a reversible data hiding technique based on histogram shifting
  (`stegano.rdh`), with a `stegano-rdh` command line tool. Unlike LSB, the
  original cover image can be recovered exactly after the message is
  extracted. Implements the method of Z. Ni, Y.-Q. Shi, N. Ansari and W. Su,
  "Reversible data hiding," IEEE Transactions on Circuits and Systems for
  Video Technology, vol. 16, no. 3, pp. 354-362, 2006
  ([doi:10.1109/TCSVT.2006.869964](https://doi.org/10.1109/TCSVT.2006.869964)).
  Thanks to Eesh Saxena
  ([#71](https://github.com/cedricbonhomme/Stegano/pull/71)).


### 2.4.1 (2026-03-27)

- Optimized red channel `hide()` and `reveal()` to stop iterating after the
  message is fully written/read.
- Replaced O(n²) string concatenation in red channel `reveal()` with list
  accumulation.


### 2.4.0 (2026-03-27)

- Added input validation for message length in the red channel `reveal()` function
  ([#66](https://github.com/cedricbonhomme/Stegano/pull/66)).
- Updated dependencies.


### 2.3.0 (2026-03-15)

- Updated dependencies, especially Pillow (version 12).


### 2.2.0 (2026-02-14)

- Fixed `shi_tomashi` generator not working from the `stegano-lsb` CLI due to
  blanket `int()` coercion of generator arguments (#56).
- Standardized exifHeader CLI (#63).
- Updated dependencies.


### 2.1.0 (2026-01-20)

- Major performance optimization: 50-1000x speedup for steganography operations.
- Replaced slow `getpixel()`/`putpixel()` calls with direct pixel access via `load()` interface.
- Fixed O(n²) string joining in message length prefix parsing with incremental accumulation.
- All changes maintain full backward compatibility.
- Added performance benchmark script.


### 2.0.0 (2025-06-22)

- Added functions for hiding/revealing messages in PCM encoded .wav files.
  ([#54](https://github.com/cedricbonhomme/Stegano/pull/54))
- Improved typing.
- Updated dependencies.


### 1.0.1 (2025-05-03)

- Improved the packaging configuration for the command line (stegano.console).


### 1.0.0 (2025-04-26)

- Updated dependencies.
- Improved the packaging configuration.
- Fixed typing errors.


### 0.11.5 (2025-02-13)

- Updated dependencies.
- Aligned pyproject.toml with the standard specification.
- Publishing to PyPI using a Trusted Publisher.


### 0.11.4 (2024-09-07)

- Added a parameter, close_file, to lsb.reveal in order to
  specify if the file must be closed at the end of the processing.


### 0.11.3 (2024-01-02)

- Stegano now supports Python 3.12. Support of Python 3.8 has been removed.


### 0.11.2 (2023-05-23)

- improved typing of various functions;
- updated dependencies.


### 0.11.1 (2022-11-20)

- Fixed a bug in the command line when no sub-command is specified.


### 0.11.0 (2022-11-20)

- Reduced memory footprint and processing speed,
  the modules ``lsb`` and ``lsbset`` have been merged
  ([PR #34](https://github.com/cedricbonhomme/Stegano/pull/34)).


### 0.10.2 (2022-01-13)

- Stegano now uses Pillow 9.0.0 (CVE-2022-22815).


### 0.10.1 (2021-11-30)

- Stegano now uses OpenCV Python 4.5.4 abd Numpy 1.21.4.


### 0.10.0 (2021-11-29)

- new: Implemented Shi-Tomashi corner generator
  ([PR #32](https://github.com/cedricbonhomme/Stegano/pull/32)).
  Implemented by thundersparkf (see CONTRIBUTORS.md file).


### 0.9.9 (2021-07-02)

- Stegano now uses Pillow 8.3.0.


### 0.9.8 (2019-12-20)

- Stegano is now using poetry;
- minor improvements to the command line.


### 0.9.7 (2019-10-27)

- fixed markdown of the previous release.


### 0.9.6 (2019-10-27)

- fixed markdown of the previous release;


### 0.9.5 (2019-10-27)

- updated dependencies;
- home page of the project is now: https://github.com/cedricbonhomme/Stegano


### 0.9.4 (2019-06-05)

- new: Implemented LFSR generator (with tests and CLI)
  ([PR #27](https://github.com/cedricbonhomme/Stegano/pull/27))
- new: Implemented Ackermann generators CLI interface
  ([PR #26](https://github.com/cedricbonhomme/Stegano/pull/26))
- new: The Ackermann functions are not actual generators
  ([#24](https://github.com/cedricbonhomme/Stegano/issues/24))
- new: add a shift parameter for the lsbmodule
  ([#25](https://github.com/cedricbonhomme/Stegano/issues/25))
- fix: lsbset.hide cause .png transparent area lost
  ([#23](https://github.com/cedricbonhomme/Stegano/issues/23))


### 0.9.3 (2019-04-10)

- it is now possible to either pass the location of an image or directly pass
  an already opened Image.Image to the hide and reveal methods;
- code re-formatted a bit with black.


### 0.9.2 (2019-04-04)

- updated Pillow dependency to version 6.0.0 in order to fix a bug when opening
  some PNG files (https://github.com/python-pillow/Pillow/issues/3557).


### 0.9.1 (2019-03-06)

- updated Pillow dependency in order to fix a bug when opening some PNG files.


### 0.9.0 (2018-12-18)

- added the possibility to shift the encoded bits when using the lsbset module.


### 0.8.6 (2018-11-05)

- fixed a potential security issue related to CVE-2018-18074.


### 0.8.5 (2018-04-18)

- Fixed an encoding problem which occured on Windows during the installation
  of the module.


### 0.8.4 (2018-02-28)

- Stegano is ready for use with pipenv and pipsi.


### 0.8.3 (2018-02-23)

- the recommended way to install Stegano is now to use pipenv.


### 0.8.2 (2017-12-20)

- Fixed a bug with the new 'encoding' function when using Stegano as a command
  line tool. No default value was set. Default value is UTF-8.


### 0.8.1 (2017-05-16)

- it is now possible to specify the encoding (UTF-8 or UTF-32LE) of the message
  to hide/reveal through the command line;
- the help of the command line now displays the available choices for the
  arguments, if it is necessary (list of available encodings, list of available
  generators);
- tests expected results lies now in a dedicated folder;
- a script has been added in order to get proper exit code check for mypy.


### 0.8 (2017-05-06)

- updated command line. All commands are now prefixed with *stegano-*;
- improved type hints;
- it is possible to load and save images from and to file objects (BytesIO);
- improved checks when revealing a message with the lsbset module fails.


### 0.7.1 (2017-05-05)

- improved generators for the lsb-set module;
- improved tests for the generators;
- improved type hints.


### 0.7 (2017-05-04)

- unicode is now supported. By default UTF-8 encoding is used. UTF-32LE can also
  be used to hide non-ASCII characters. UTF-8 (8 bits) is the default choice
  since it is possible to hide longer messages with it.
- improved checks with type hints.


### 0.6.9 (2017-03-10)

- introduces some type hints (PEP 484);
- more tests for the generators and for the tools module;
- updated descriptions of generators;
- fixed a bug with a generator that has been previously renamed.


### 0.6.8 (2017-03-08)

- bugfix: fixed #12: Error when revealing a hidden binary file in an image.


### 0.6.7 (2017-02-21)

- bugfix: added missing dependency in the setup.py file.


### 0.6.6 (2017-02-20)

- improved docstrings for the desciption of the generators;
- improved the command which displays the list of generators.


### 0.6.5 (2017-02-16)

- added a command to list all available generators for the lsb-set module;
- test when the data image is coming via byte stream, for the lsb module.


### 0.6.4 (2017-02-06)

- a command line for the 'red' module has been added;
- bugfix: fixed a bug in the lsb-set command line when the generator wasn't
  specified by the user.


### 0.6.3 (2017-01-29)

- Support for transparent PNG images has been added (lsb and lsbset modules).


### 0.6.2 (2017-01-19)

- bugfix: solved a bug when the image data is coming via byte streams (ByteIO),
  for the exifHeader hiding method.


### 0.6.1 (2016-08-25)

- reorganization of the steganalysis sub-module.


### 0.6 (2016-08-04)

- improvements of the command line of Stéganô. The use of Stéganô through the
  command line has slightly changed ('hide' and 'reveal' are now sub-parameters
  of the command line). No changes if you use Stéganô as a module in your
  software. The documentation has been updated accordingly.


### 0.5.5 (2016-08-03)

- bugfix: Incorrect padding size in `base642string` in tools.base642binary().


### 0.5.4 (2016-05-22)

- the generator provided to the functions lsbset.hide() and lsbset.reveal() is
  now a function. This is more convenient for a user who wants to use a custom
  generator (not in the module lsbset.generators).
- performance improvements for the lsb and lsbset modules.


### 0.5.3 (2016-05-19)

- reorganization of all modules. No impact for the users of Stegano.


### 0.5.2 (2016-05-18)

- improvements and bug fixes for the exifHeader module;
- added unit tests for the exifHeader module;
- improvements of the documentation.


### 0.5.1 (2016-04-16)

- minor improvements and bug fixes;
- added unit tests for the slsb and slsbset modules.


### 0.5 (2016-03-18)

- management of greyscale images.


### 0.4.6 (2016-03-12)

- bugfix when the length of the message to hide is not divisible by 3,
  for the slsb and slsbset module.


### 0.4.5 (2015-12-23)

- bugfix.


### 0.4.4 (2015-12-23)

- new project home page;
- minor updated to the documentation.


### 0.4.3 (2015-10-06)

- bug fixes for Python 3;
- bug fixes in the scripts in *./bin*.


### 0.4.2 (2015-10-05)

- first stable release on PypI.


### 0.4 (2012-01-02)

This release introduces a more advanced LSB (Least Significant Bit) method
based on integers sets. The sets generated with Python generators
(Sieve of Eratosthenes, Fermat, Carmichael numbers, etc.) are used to select
the pixels used to hide the information. You can use these new methods in your
Python codes as a Python module or as a program in your scripts.


### 0.3 (2011-04-15)

- you can now use Stéganô as a library in your Python program;
  (python setup.py install) or as a 'program' thanks to the scripts provided
  in the bin directory;
- new documentation (reStructuredText) comes with Stéganô.


### 0.2 (2011-03-24)

- this release introduces some bugfixes and a major speed improvement of the
  *reveal* function for the LSB method. Moreover it is now possible to hide a
  binary file (ogg, executable, etc.);
- a new technique for hiding/revealing a message in a JPEG picture by using the
  description field of the image is provided.
