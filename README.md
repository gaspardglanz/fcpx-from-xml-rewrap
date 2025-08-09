# FCPX From XML Rewrap

This Python tool fixes Final Cut Pro X's infamous "Matching names found, but files are not compatible" relink error.

## What it does
- Extracts **timecode**, **audio channels**, and **sample rate** from your `.fcpxml`
- Rewraps compressed media **without re-encoding** to match original metadata
- Outputs media that FCPX will accept for relinking

## Requirements
- Python 3.8+
- FFmpeg installed (`brew install ffmpeg` on macOS)

## Usage
1. In Final Cut Pro X, export your project XML (`File → Export XML…`)
2. Save as `Info.fcpxml`
3. Run:
   ```bash
   python3 fcpx_from_xml_rewrap.py
   ```
4. Drag & drop:
   - Your `Info.fcpxml`
   - Your compressed media folder
5. Relink in FCPX using the generated `FCP_FIXED_MEDIA` folder

## License
MIT License © 2025 Gaspard Glanz
