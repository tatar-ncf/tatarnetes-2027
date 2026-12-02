#!/usr/bin/env python3
"""Package existing renders, without importing build.py or rendering anything.

A month is released only when both formats contain every expected daily PNG
with the expected dimensions. Re-run after concurrent rendering has finished.
PNG members use ZIP_STORED. Other files use ZIP_DEFLATED.
"""
from pathlib import Path
import argparse
import calendar
import hashlib
import os
import shutil
import struct
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MONTHS = 'january february march april may june july august september october november december'.split()


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def files_under(path, prefix):
    return [(p, (Path(prefix) / p.relative_to(path)).as_posix())
            for p in sorted(path.rglob('*'))
            if p.is_file() and not any(s.startswith('.') or s == '__pycache__' for s in p.relative_to(path).parts)]


def check_png(path, dimensions):
    if not path.is_file():
        return False
    with path.open('rb') as f:
        header = f.read(24)
        if len(header) != 24 or header[:8] != b'\x89PNG\r\n\x1a\n' or header[12:16] != b'IHDR':
            return False
        if struct.unpack('>II', header[16:24]) != dimensions:
            return False
        # Detect unfinished renderer output without decoding huge images.
        f.seek(-12, os.SEEK_END)
        return f.read() == b'\x00\x00\x00\x00IEND\xaeB`\x82'


def pack(target, members):
    names = [name for _, name in members]
    if len(names) != len(set(names)):
        raise ValueError(f'Duplicate archive names in {target}')
    with zipfile.ZipFile(target, 'w', allowZip64=True) as z:
        for source, name in members:
            before = source.stat()
            z.write(source, name, compress_type=zipfile.ZIP_STORED if source.suffix.lower() == '.png' else zipfile.ZIP_DEFLATED)
            after = source.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise RuntimeError(f'Source changed while packing: {source}; retry once rendering finishes.')
    verify(target)


def verify(path):
    with zipfile.ZipFile(path) as z:
        bad = z.testzip()
        if bad:
            raise ValueError(f'{path}: CRC failed for {bad}')
        for info in z.infolist():
            name = Path(info.filename)
            if name.is_absolute() or '..' in name.parts:
                raise ValueError(f'Unsafe archive path: {info.filename}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'out', help='Rendered input directory (default: repository out/)')
    args = parser.parse_args()
    out = args.out.resolve()
    release = out / 'release'
    release.mkdir(parents=True, exist_ok=True)
    jobs, skipped, expected = [], [], set()
    for month, folder in enumerate(MONTHS, 1):
        dates = [f'2027-{month:02d}-{d:02d}' for d in range(1, calendar.monthrange(2027, month)[1]+1)]
        month_jobs, missing = [], []
        for kind, size in [('desktop', (3840, 2160)), ('phone', (1290, 2796))]:
            name = f'tatar-2027-{month:02d}-{folder}-{kind}.zip'
            expected.add(name)
            members = [(out / folder / kind / (date + '.png'), f'{kind}/{date}.png') for date in dates]
            absent = [p.stem for p, _ in members if not check_png(p, size)]
            if absent:
                missing.append(f'{kind}: ' + ', '.join(absent))
            month_jobs.append((name, members))
        if missing:
            skipped.append(f'{folder}: missing or incomplete/invalid PNGs — ' + '; '.join(missing))
        else:
            jobs.extend(month_jobs)
    groups = {
        'stickers': [(out / 'stickers', 'stickers'), (out / 'print', 'print')],
        'emoji': [(out / 'emoji', 'emoji')],
        'backgrounds': [(out / 'backgrounds', 'backgrounds')],
        'themes': [(out / 'themes', 'themes')],
        'autochange': [(ROOT / 'autochange', 'autochange')],
    }
    for kind, folders in groups.items():
        name = f'tatar-2027-{kind}.zip'
        expected.add(name)
        members = []
        missing = []
        for folder, prefix in folders:
            found = files_under(folder, prefix)
            if not found:
                missing.append(str(folder))
            members.extend(found)
        if missing:
            skipped.append(f'{kind}: missing or empty ' + ', '.join(missing))
            continue
        if kind in ('themes', 'autochange'):
            guide = ROOT / (kind + '.md')
            if guide.is_file():
                members.append((guide, guide.name))
        jobs.append((name, members))
    slack_name = 'tatar-2027-slack-emoji.zip'
    expected.add(slack_name)
    slack = out / 'slack-emoji.zip'
    archives = []
    # Stage all output before replacing the previous complete release.
    with tempfile.TemporaryDirectory(prefix='.release-', dir=out) as staging:
        stage = Path(staging)
        for name, members in jobs:
            pack(stage / name, members)
            archives.append(name)
            print(f'{name}: {len(members)} files, {(stage / name).stat().st_size:,} bytes; ZIP OK')
        if slack.is_file():
            before = digest(slack)
            shutil.copyfile(slack, stage / slack_name)
            if digest(stage / slack_name) != before or digest(slack) != before:
                raise RuntimeError('Slack ZIP changed while copying; retry.')
            verify(stage / slack_name)
            archives.append(slack_name)
            print(f'{slack_name}: copied unchanged; ZIP OK')
        else:
            skipped.append('slack-emoji: out/slack-emoji.zip is absent')
        archives.sort()
        sums = ''.join(f'{digest(stage / name)}  {name}\n' for name in archives)
        (stage / 'SHA256SUMS').write_text(sums, encoding='utf-8')
        rows = '\n'.join(f'| [{name}]({name}) | {(stage/name).stat().st_size:,} | {(stage/name).stat().st_size/1048576:.2f} |' for name in archives)
        notes = ('# Tatarnetes 2027 release\n\nPackaged from existing renders; nothing was re-rendered.\n'
                 'Month archives contain desktop/YYYY-MM-DD.png or phone/YYYY-MM-DD.png.\n'
                 'A month is included only when both formats have every day.\n'
                 'PNG members are stored without recompression; the Slack ZIP is copied as-is.\n'
                 'ZIP CRCs and SHA-256 hashes are verified.\n\n'
                 'Verify downloads with `shasum -a 256 -c SHA256SUMS` from this directory.\n\n'
                 '| Archive | Bytes | MiB |\n|---|---:|---:|\n' + rows + '\n\n'
                 '## Missing assets\n\n' + ('\n'.join('- '+s for s in skipped) if skipped else 'None.') + '\n')
        (stage / 'release-notes.md').write_text(notes, encoding='utf-8')
        for name in [*archives, 'SHA256SUMS', 'release-notes.md']:
            os.replace(stage / name, release / name)
        # Remove only stale archives owned by this packager, never arbitrary files.
        for name in expected - set(archives):
            (release / name).unlink(missing_ok=True)
    for line in (release / 'SHA256SUMS').read_text().splitlines():
        checksum, name = line.split('  ', 1)
        if digest(release / name) != checksum:
            raise RuntimeError(f'Checksum mismatch: {name}')
    for message in skipped:
        print('SKIP:', message)
    print(f'Validated {len(archives)} archives and SHA256SUMS in {release}')
    print('Keep out/release/ untracked: add out/release/ to .gitignore if not already covered.')


if __name__ == '__main__':
    main()
