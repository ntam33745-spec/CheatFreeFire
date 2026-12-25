#!/usr/bin/env python3
"""Tao URL ABHotUpdate + dong fileinfo cho asset bundle mod (Free Fire).

Cach dung:
  python3 build_abhot_url.py <file_bundle> <duong_dan_trong_game> [--platform ios] [--version 1.132.11] [--base https://host/] [--gz-out DIR] [--patch-fileinfo FILEINFO]

Vi du:
  python3 build_abhot_url.py cache_res.bin cache_res
  python3 build_abhot_url.py assetindexer.bin avatar/assetindexer --platform ios --version 1.132.11
"""
import argparse
import base64
import gzip
import hashlib
import io
import os


def b64_sha1(data):
    return base64.b64encode(hashlib.sha1(data).digest()).decode()


def enc_hash(h):
    return h.replace('+', '~2B').replace('/', '~2F').replace('=', '~3D')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('internal_path', help='vd: cache_res hoac avatar/assetindexer')
    ap.add_argument('--platform', default='ios')
    ap.add_argument('--version', default='1.132.11')
    ap.add_argument('--base', default='https://dl.gmc.freefiremobile.com/live/ABHotUpdates/')
    ap.add_argument('--gz-out', default=None, help='thu muc ghi file .gz de host')
    ap.add_argument('--patch-fileinfo', default=None, help='file fileinfo can sua dong tuong ung')
    a = ap.parse_args()

    raw = open(a.file, 'rb').read()
    h1 = b64_sha1(raw)
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode='wb', compresslevel=9, mtime=0) as g:
        g.write(raw)
    comp = buf.getvalue()
    h2 = b64_sha1(comp)

    name = a.internal_path.split('/')[-1]
    hosted = name + '.' + enc_hash(h2)
    url = (a.base.rstrip('/') + '/' + a.platform + '/' + a.version +
           '/gameassetbundles/' + a.internal_path + '.' + enc_hash(h2))
    line = '%s,%s,%d,0,%s,%d,True,0' % (a.internal_path, h1, len(raw), h2, len(comp))

    print('URL        :', url)
    print('Ten file   :', hosted)
    print('Local name :', name + '.' + enc_hash(h1))
    print('fileinfo   :', line)
    print('size raw/gz:', len(raw), '/', len(comp))

    if a.gz_out:
        p = os.path.join(a.gz_out, a.platform, a.version, 'gameassetbundles', a.internal_path + '.' + enc_hash(h2))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(comp)
        print('Da ghi     :', p)

    if a.patch_fileinfo:
        lines = open(a.patch_fileinfo, encoding='utf-8').read().splitlines()
        hit = False
        for i, ln in enumerate(lines):
            if ln.split(',', 1)[0] == a.internal_path:
                lines[i] = line
                hit = True
        if not hit:
            print('Khong tim thay dong', a.internal_path, 'trong fileinfo')
        open(a.patch_fileinfo, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
        print('Da patch fileinfo:', a.patch_fileinfo)


if __name__ == '__main__':
    main()
