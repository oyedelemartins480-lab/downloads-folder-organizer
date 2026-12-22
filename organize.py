"""Sort the files in a folder into sub-folders by type. Preview by default."""
import argparse, shutil
from pathlib import Path

KINDS = {"Images": "jpg jpeg png gif webp svg", "Documents": "pdf doc docx txt md ppt pptx xls xlsx csv",
         "Video": "mp4 mkv mov", "Audio": "mp3 wav m4a", "Archives": "zip rar 7z tar gz",
         "Installers": "exe msi apk dmg deb"}


def destination(path):
    ext = path.suffix.lower().lstrip(".")
    return next((k for k, v in KINDS.items() if ext in v.split()), "Other")


def organize(folder, apply=False):
    moves = []
    for p in sorted(Path(folder).iterdir()):
        if not p.is_file() or p.name.startswith("."):
            continue
        target = p.parent / destination(p) / p.name
        n = 1
        while target.exists():
            target = target.with_name(f"{p.stem} ({n}){p.suffix}")
            n += 1
        moves.append((p, target))
        if apply:
            target.parent.mkdir(exist_ok=True)
            shutil.move(p, target)
    return moves


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("folder")
    a.add_argument("--apply", action="store_true")
    args = a.parse_args()
    for src, dst in organize(args.folder, args.apply):
        print(f"{src.name} -> {dst.parent.name}/{dst.name}")
    if not args.apply:
        print("Preview only. Add --apply to move the files.")
