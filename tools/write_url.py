#!/usr/bin/env python3
import os
import pathlib


def pages_url_from_repo():
    repo = os.environ.get('GITHUB_REPOSITORY', '').strip()
    if '/' not in repo:
        return ''
    owner, name = repo.split('/', 1)
    owner = owner.lower()
    if name.lower() == owner + '.github.io':
        return 'https://%s.github.io/' % owner
    return 'https://%s.github.io/%s/' % (owner, name)


def main():
    url = (os.environ.get('PAGE_URL') or '').strip()
    if not url:
        url = pages_url_from_repo()
    if not url:
        print('cannot resolve pages url')
        return 1
    if not url.endswith('/'):
        url += '/'

    pathlib.Path('url.txt').write_text(url + '\n', encoding='utf-8')
    print('url.txt ->', url)
    print('fileinfo   ->', url + 'android/1.132.11/fileinfo')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
