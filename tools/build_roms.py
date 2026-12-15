"""Build EmDav Sega ST-V images locally from user-supplied ZIP files. GPL-3.0."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, BadZipFile


def build(entry, pool):
    """Place each chip at its offset. Unused space stays zero."""
    data = bytearray(entry['size'])
    for name, size, crc, offset, mode in entry['chips']:
        path, member = pool[size, crc]
        with ZipFile(path) as archive:
            chip = archive.read(member)
        if mode == 'swap':
            swapped = bytearray(size)
            swapped[0::2], swapped[1::2] = chip[1::2], chip[0::2]
            chip = swapped
        if mode in ('even', 'odd'):
            data[offset + (mode == 'odd'):offset + 2 * size:2] = chip
        else:
            part = chip[:len(data) - offset]
            data[offset:offset + len(part)] = part
    return data


def save(target, data):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_bytes() != data:
            print('Existing file differs, skipping', target)
            return False
    else:
        with target.open('xb') as output:
            output.write(data)
    print('Verified', target)
    return True


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('directory', type=Path, help='folder of individual game ZIP files and stvbios.zip')
    cli.add_argument('--out', type=Path, default=Path('Assets/stv/common'), help='output folder')
    cli.add_argument('--game', help='one output name without .stv')
    args = cli.parse_args()
    manifest = json.loads(Path(__file__).with_name('games.json').read_text(encoding='utf8'))
    games, bios = manifest['games'], manifest['bios']
    if args.game and args.game not in games:
        cli.error('Choose one of ' + ', '.join(games))
    if not args.directory.is_dir():
        cli.error('Game archive directory not found')
    wanted = {(c[1], c[2]) for group in (games, bios) for e in group.values() for c in e['chips']}
    pool = {}
    for path in sorted(args.directory.iterdir()):
        if not path.is_file() or path.suffix.lower() != '.zip':
            continue
        try:
            with ZipFile(path) as archive:
                for item in archive.infolist():
                    key = item.file_size, f'{item.CRC:08x}'
                    if key in wanted:
                        pool.setdefault(key, (path, item.filename))
        except (OSError, BadZipFile) as error:
            print(path.name, error)
    made = failures = 0
    needed = []
    for name, game in games.items():
        if args.game and name != args.game:
            continue
        missing = sorted({c[0] for c in game['chips'] if (c[1], c[2]) not in pool})
        if missing:
            # Stay quiet about games the user did not supply.
            if args.game or (args.directory / game['archive']).is_file():
                print(name, 'missing', ', '.join(missing))
                failures += 1
            continue
        try:
            data = build(game, pool)
        except (OSError, BadZipFile, RuntimeError, ValueError) as error:
            print(name, error)
            failures += 1
            continue
        if hashlib.sha256(data).hexdigest() != game['sha256']:
            print(name, 'failed final SHA-256 check')
            failures += 1
            continue
        if not save(args.out / game['image'], data) or not save(args.out / game['mode'], bytes.fromhex(game['config'])):
            failures += 1
            continue
        made += 1
        if game['bios'] not in needed:
            needed.append(game['bios'])
    for name in needed:
        entry = bios[name]
        missing = [c[0] for c in entry['chips'] if (c[1], c[2]) not in pool]
        if missing:
            print(name, 'missing', ', '.join(missing), 'from', entry['archive'])
            failures += 1
            continue
        try:
            data = build(entry, pool)
        except (OSError, BadZipFile, RuntimeError, ValueError) as error:
            print(name, error)
            failures += 1
            continue
        if hashlib.sha256(data).hexdigest() != entry['sha256'] or not save(args.out / name, data):
            print(name, 'was not written')
            failures += 1
    print(made, 'verified games')
    return int(not made or failures > 0)


if __name__ == '__main__':
    raise SystemExit(main())
