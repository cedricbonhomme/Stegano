---
title: Using Stegano as a Python module
---

You can find more examples in the
[unit tests directory](https://git.sr.ht/~cedric/stegano/tree/master/item/tests).

# LSB method

```python
Python 3.11.0 (main, Oct 31 2022, 15:15:22) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from stegano import lsb
>>> secret = lsb.hide("./tests/sample-files/Lenna.png", "Hello world!")
>>> secret.save("./Lenna-secret.png")
>>> print(lsb.reveal("./Lenna-secret.png"))
Hello world!
```

# LSB method with sets

Sets are used in order to select the pixels where the message will be hidden.

```python
Python 3.11.0 (main, Oct 31 2022, 15:15:22) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from stegano import lsb
>>> from stegano.lsb import generators

# Hide a secret with the Sieve of Eratosthenes
>>> secret_message = "Hello World!"
>>> secret_image = lsb.hide("./tests/sample-files/Lenna.png", secret_message, generators.eratosthenes())
>>> secret_image.save("./image.png")

# Try to decode with another generator
>>> message = lsb.reveal("./image.png", generators.fibonacci())
Traceback (most recent call last):
  ...
IndexError: image index out of range

# Decode with Eratosthenes
>>> message = lsb.reveal("./image.png", generators.eratosthenes())
>>> message
'Hello World!'

>>> # Generators available
>>> import inspect
>>> all_generators = inspect.getmembers(generators, inspect.isfunction)
>>> for generator in all_generators:
...     print(generator[0], generator[1].__doc__)
...
LFSR LFSR generator of the given size
    https://en.wikipedia.org/wiki/Linear-feedback_shift_register

ackermann Ackermann encapsulated in a generator.
ackermann_fast Ackermann number.
ackermann_naive Naive Ackermann encapsulated in a generator.
ackermann_slow Ackermann number.
carmichael Composite numbers n such that a^(n-1) == 1 (mod n) for every a coprime
    to n.
    https://oeis.org/A002997

composite Generate the composite numbers using the sieve of Eratosthenes.
    https://oeis.org/A002808

eratosthenes Generate the prime numbers with the sieve of Eratosthenes.
    https://oeis.org/A000040

fermat Generate the n-th Fermat Number.
    https://oeis.org/A000215

fibonacci Generate the sequence of Fibonacci.
    https://oeis.org/A000045

identity f(x) = x
log_gen Logarithmic generator.
mersenne Generate 2^p - 1, where p is prime.
    https://oeis.org/A001348

shi_tomashi Shi-Tomachi corner generator of the given points
    https://docs.opencv.org/4.x/d4/d8c/tutorial_py_shi_tomasi.html

triangular_numbers Triangular numbers: a(n) = C(n+1,2) = n(n+1)/2 = 0+1+2+...+n.
    http://oeis.org/A000217
```

# Reversible data hiding (histogram shifting)

Unlike the LSB technique, histogram shifting is *reversible*: once the message
has been extracted, the original cover image can be reconstructed
pixel-for-pixel with `recover()`. It implements the method of Ni et al.,
*Reversible data hiding*, IEEE TCSVT, 2006.

```python
Python 3.11.0 (main, Oct 31 2022, 15:15:22) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from stegano import rdh
>>> secret = rdh.hide("./tests/sample-files/Lenna-grayscale.png", "Hello world!")
>>> secret.save("./Lenna-secret.png")
>>> print(rdh.reveal("./Lenna-secret.png"))
Hello world!

# The original cover is recovered exactly.
>>> from PIL import Image
>>> original = Image.open("./tests/sample-files/Lenna-grayscale.png").convert("L")
>>> recovered = rdh.recover("./Lenna-secret.png")
>>> recovered.tobytes() == original.tobytes()
True

# How many bytes fit in a given cover.
>>> rdh.capacity("./tests/sample-files/Lenna-grayscale.png")
303
```

# WAV audio files

The message is hidden in the least significant bit of the audio samples. Only
uncompressed (PCM) WAV files are supported.

Unlike the techniques for images, `hide()` returns nothing: it writes the result to the
output file given as third argument.

```python
Python 3.11.0 (main, Oct 31 2022, 15:15:22) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from stegano import wav
>>> wav.hide("./tests/sample-files/free-software-song.wav", "Hello world!", "./song-secret.wav")
>>> print(wav.reveal("./song-secret.wav"))
Hello world!
```

**Never use the same file as input and output**: its content would be lost.

The default encoding is UTF-8. To use UTF-32LE, give `encoding="UTF-32LE"` to both
`hide()` and `reveal()`. The message is limited to 255 bytes, see the [limits](limits.md).

There is no command line tool for this technique.

# Description field of the image

For JPEG and TIFF images.

```python
Python 3.11.0 (main, Oct 31 2022, 15:15:22) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from stegano import exifHeader
>>> secret = exifHeader.hide("./tests/sample-files/20160505T130442.jpg",
                        "./image.jpg", secret_message="Hello world!")
>>> exifHeader.reveal("./image.jpg")
b'Hello world!'
```

`reveal()` returns bytes: use `.decode()` to get a string.
