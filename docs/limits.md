---
title: Limits and compatibility
---

# Output formats

The LSB, red channel and reversible techniques write the message in the values of the
pixels. The output image must be saved in a lossless format, such as PNG, BMP or TIFF.

Never save it as a JPEG, even with the best quality: the compression changes the pixels
and the message is lost. **No error is reported when the image is saved**:

```bash
$ stegano-lsb hide -i ./tests/sample-files/Lenna.png -m 'Hello World!' -o ./Lenna_enc.jpg
$ stegano-lsb reveal -i ./Lenna_enc.jpg
Impossible to detect message.
```

For the same reason, the message does not survive if the image is resized, or
compressed again by a website or a messaging application.

A JPEG image can be used as input, as long as the output is in a lossless format.

The technique based on the description field is different: it works with JPEG and TIFF
images only, and the message is lost if the metadata of the image are removed.

# Size of the message

| Technique | Maximum size |
| --- | --- |
| LSB | 3 bits per pixel, including a short prefix which stores the length |
| Red channel | 254 characters |
| Reversible (histogram shifting) | depends on the image: use `rdh.capacity()` |
| Description field | in a JPEG image, 64 KB for all the EXIF metadata |
| WAV | 255 bytes, and one bit per audio sample |

An error is raised when the message is too long.

Sizes in bytes are those of the encoded message. In UTF-8, an accented letter takes 2
bytes and an emoji usually 4, except with the reversible technique, where every accepted
character takes 1 byte. In UTF-32LE, every character takes 4 bytes. A file hidden
with `stegano-lsb hide -f` is first encoded in base64, which makes it a third larger.

The reversible technique needs at least one value between 0 and 255 which no pixel uses.
Some images, often photos, have none: `hide()` and `capacity()` then raise a `ValueError`.
The image must be in grayscale, RGB or RGBA.

## Effect of the generators

With the LSB technique, a generator selects only some of the pixels, so there is less
room for the message. For example, in an image of 512 x 512 pixels:

| Generator | Longest message (bytes) |
| --- | --- |
| `identity` (default) | 98298 |
| `eratosthenes` | 8620 |
| `triangular_numbers` | 267 |
| `shi_tomashi` (100 corners, the default) | 34 |
| `log_gen` | 14 |
| `fibonacci` | 7 |
| `fermat`, `mersenne` | 0 |

The value for `shi_tomashi` was measured with `Lenna.png`: it depends on the number of
corners found in the image.

If a generator runs out of pixels, `lsb.hide()` raises an `IndexError`.

# Characters

The red channel technique stores one character per pixel, as a value between 0 and 255.
Other characters, such as emojis, are replaced **without any error**: `Noël 🍕` is
revealed as `Noël ÿ`. Use another technique for these messages.

The reversible technique only accepts characters up to U+00FF with the UTF-8 encoding, and
raises a `ValueError` for the others. Use the UTF-32LE encoding for these messages.

The other techniques support all the Unicode characters.

# Messages hidden with an older version

The format of the hidden messages changed in Stegano 3.0.0. A message hidden with
Stegano 2.5.0 or older can only be revealed by the current version in these cases:

- LSB: the message is pure ASCII, with the UTF-8 encoding;
- WAV: the message is pure ASCII, with the UTF-8 encoding, and the audio file uses 8-bit
  samples.

Hide the other messages again with the current version. If you no longer have the original
message, reveal it first with the old version:

```bash
$ pipx run --spec 'stegano==2.5.0' stegano-lsb reveal -i ./old.png
```

# Security

Stegano hides messages, but does not encrypt them: anyone who knows the technique, and the
generator if there is one, can reveal the message. Encrypt it first if it is confidential.
