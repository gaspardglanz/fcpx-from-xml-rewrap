# fcpx_from_xml_rewrap.py
# Final Cut Pro X - Relink Fix Tool
# (c) 2025 Gaspard Glanz
# Licensed under the MIT License

import xml.etree.ElementTree as ET
from pathlib import Path
import subprocess

def parse_fcpxml(path):
    tree = ET.parse(path)
    root = tree.getroot()
    assets = {}
    for asset in root.findall('.//asset'):
        src = asset.get('src')
        if not src:
            continue
        name = Path(src).stem
        tc = asset.get('start', '00:00:00:00')
        ch = int(asset.get('audioChannels', '2'))
        sr = int(asset.get('audioSampleRate', '48000'))
        assets[name] = {'tc': tc, 'channels': ch, 'sr': sr}
    return assets

def rewrap_video(src_path, dst_path, meta):
    cmd = [
        'ffmpeg', '-y', '-i', str(src_path),
        '-c', 'copy',
        '-timecode', meta['tc'],
        '-ar', str(meta['sr']),
        str(dst_path)
    ]
    subprocess.run(cmd)

def main():
    print("=== FCPXML → Rewrap (TC/ch/sr, no video re-encode) ===")
    xml_path = Path(input("Drag & drop your FCPXML (.fcpxml) then Enter:
> ").strip().strip('"'))
    media_dir = Path(input("Drag & drop your COMPRESSED MEDIA folder then Enter:
> ").strip().strip('"'))

    assets = parse_fcpxml(xml_path)

    output_dir = xml_path.parent / "FCP_FIXED_MEDIA"
    output_dir.mkdir(exist_ok=True)

    for file in media_dir.iterdir():
        if file.is_file():
            name = file.stem
            if name in assets:
                meta = assets[name]
                out_path = output_dir / file.name
                rewrap_video(file, out_path, meta)

    print(f"[DONE] Fixed media in: {output_dir}")

if __name__ == "__main__":
    main()
