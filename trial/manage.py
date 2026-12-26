"""Append one anonymous per-installation fingerprint. There are no lease dates."""
import os
import re
from pathlib import Path

def approve(data, code):
    code = code.strip().upper().replace('-', '')
    if not re.fullmatch('[0-9A-F]{32}', code):
        raise ValueError('Скопируйте 32 символа кода из MRIAtlas Trial')
    header, *rows = data.splitlines()
    if header != 'MRIATLAS-1' or any(not re.fullmatch('[0-9A-F]{32}', row) for row in rows):
        raise ValueError('Invalid registry')
    return header + '\n' + ''.join(k + '\n' for k in sorted(set(rows) | {code}))

if __name__ == '__main__':
    target = Path(__file__).with_name('access.txt')
    target.write_text(approve(target.read_text(), os.environ['DEVICE']))
