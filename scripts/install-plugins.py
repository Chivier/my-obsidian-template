"""Install verified upstream releases while preserving local settings."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
plugins = {p["id"]: p for p in json.loads((root / "scripts/plugins.json").read_text(encoding="utf-8"))}
folder = root / ".obsidian/plugins"


def install(key):
    plugin = plugins[key]
    dest = folder / key
    try:
        if dest.is_symlink() or dest.resolve().parent != folder:
            raise ValueError("Unexpected plugin directory")
        dest.mkdir(exist_ok=True)
        files = plugin["files"]
        if not {"manifest.json", "main.js"} <= files.keys() <= {"manifest.json", "main.js", "styles.css"}:
            raise ValueError("Unexpected release files")
        if any((dest / name).exists() or (dest / name).is_symlink() for name in files):
            if all(not (dest / f).is_symlink() and (dest / f).is_file()
                   and hashlib.sha256((dest / f).read_bytes()).hexdigest() == digest
                   for f, digest in files.items()):
                return key, "already installed"
            raise ValueError("Existing installation differs. Left unchanged.")
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            stage = Path(tmp)
            cmd = ["gh", "release", "download", plugin["tag"], "--repo", plugin["repo"], "--dir", tmp]
            for name in files:
                cmd.extend(["--pattern", name])
            subprocess.run(cmd, check=True, timeout=180)
            for name, digest in files.items():
                if hashlib.sha256((stage / name).read_bytes()).hexdigest() != digest:
                    raise ValueError("Checksum mismatch for " + name)
            manifest = json.loads((stage / "manifest.json").read_text(encoding="utf-8"))
            if (manifest["id"], manifest["version"]) != (key, plugin["version"]):
                raise ValueError("Unexpected plugin or version")
            # Publish the manifest last. Never write data.json.
            for name in sorted(files, key=lambda f: f == "manifest.json"):
                (dest / name).hardlink_to(stage / name)
        return key, "installed"
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        return key, "ERROR " + str(error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="install all pinned releases")
    parser.add_argument("ids", nargs="*", help="plugin IDs from scripts/plugins.json")
    args = parser.parse_args()
    if args.all == bool(args.ids) or set(args.ids) - plugins.keys():
        parser.error("Use --all or valid plugin IDs")
    if folder.resolve() != folder:
        parser.error("Refusing a symlinked plugins directory")
    folder.mkdir(parents=True, exist_ok=True)
    targets = plugins if args.all else dict.fromkeys(args.ids)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(install, targets))
    for key, message in results:
        print(key, message)
    return int(any(message.startswith("ERROR") for _, message in results))


if __name__ == "__main__":
    raise SystemExit(main())
