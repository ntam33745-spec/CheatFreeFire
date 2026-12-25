#!/usr/bin/env python3
import base64
import hashlib
import os
import sys


def enc(h):
    return h.replace('+', '~2B').replace('/', '~2F').replace('=', '~3D')


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else 'android/1.132.11'
    fi = os.path.join(root, 'fileinfo')
    bad = 0
    ok = 0
    skip = 0
    for ln in open(fi, encoding='utf-8').read().splitlines():
        p = ln.split(',')
        if len(p) < 6:
            continue
        path, h2, size2 = p[0], p[4], int(p[5])
        f = os.path.join(root, 'gameassetbundles', path + '.' + enc(h2))
        if not os.path.exists(f):
            skip += 1
            continue
        data = open(f, 'rb').read()
        real = base64.b64encode(hashlib.sha1(data).digest()).decode()
        if real != h2 or len(data) != size2:
            print('MISMATCH', path, 'size', len(data), size2)
            bad += 1
        else:
            ok += 1
    print('hosted ok=%d mismatch=%d not-hosted=%d' % (ok, bad, skip))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
