# Metadata Stripper

A small Python tool that shows the hidden metadata (EXIF) inside a photo and can save a clean copy with all of it removed.

## Why this matters

When a phone or camera takes a photo, it quietly stores extra information inside the image file: the device model, the date and time, and often the **exact GPS location** where the photo was taken. If you share the original file, anyone who downloads it can read that data and find out where you were.

This tool lets you see what a photo is giving away, and remove it before you share it.

## Features

- Shows the device make and model, the software used, and the last-modified date
- Reads GPS data and converts it into map coordinates you can paste into Google Maps
- Strips **all** EXIF metadata into a new, clean copy of the image
- Keeps the photo the right way up after stripping (applies the orientation before removing the tag)
- Handles bad input without crashing: missing files, non-image files, and invalid output formats

## Installation

You need Python 3 installed.

```bash
git clone https://github.com/<your-username>/MetadataStripper.git
cd MetadataStripper
pip install -r requirements.txt
```

## Usage

```bash
python meta.py
```

The tool asks for the image's file name, shows its metadata, and then asks if you want to strip it.

### Example

```
Enter the image's name with format: photo.jpg
coordinates: 40.7484, -73.9857
Device name: samsung
Device model: SM-M315F
software used: M315FXXS4CXB1
last modified: 2026:12:16 20:21:05

strip this photo(y/n): y
Enter name for new file with format: photo_clean.jpg
```

Running the tool again on `photo_clean.jpg` shows that nothing is left:

```
Enter the image's name with format: photo_clean.jpg
no gps data found!!
Device name: unknown
Device model: unknown
software used: unknown
last modified: unknown
```

## How it works

- **Reading:** [Pillow](https://pillow.readthedocs.io) reads the EXIF data. EXIF stores each item as a number (for example `271` = Make), arranged in folders: a main folder plus sub-folders for camera settings and GPS. The tool looks up items by name and opens the GPS sub-folder.
- **GPS conversion:** GPS is stored as degrees, minutes and seconds. The tool converts it to a single decimal number with `degrees + minutes/60 + seconds/3600`, and makes it negative for South and West.
- **Stripping:** Pillow re-saves the image without passing the EXIF data along, so the new file has none. Before saving, `ImageOps.exif_transpose` rotates the actual pixels. Without that step, removing the Orientation tag would leave phone photos sideways.

## Limitations

- Stripped JPEGs are re-compressed, so the clean copy may be slightly smaller and lower quality than the original.
- Images with transparency (such as many PNG screenshots) can't be saved as JPEG. Save them as `.png` instead.
- Only the details listed above are displayed. Stripping removes all EXIF, not just those fields.

## Built with

- Python 3
- [Pillow](https://pillow.readthedocs.io)
