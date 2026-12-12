#!/usr/bin/env python3
"""Freeze one validated DorkPipe package store."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import tarfile

import candidate_contract
from validate_package_store import validate


MAX_FILE_BYTES = 128 << 20
MAX_TOTAL_BYTES = 512 << 20
MAX_METADATA_BYTES = 64 << 10
ARCHIVE_NAME = 'dorkpipe-packages-0.6.5-linux-amd64.tar.gz'


def read_regular(path, maximum):
    candidate_contract.regular_file(path, maximum)
    with path.open('rb') as stream:
        payload = stream.read(maximum + 1)
    if len(payload) > maximum:
        raise ValueError(f'File exceeds delivery capacity: {path}')
    return payload


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical_json(value):
    return (json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8')


def add_tar_member(archive, name, data):
    member = tarfile.TarInfo(name)
    member.size = len(data)
    member.mode = 0o644
    member.mtime = 0
    member.uid = 0
    member.gid = 0
    member.uname = ''
    member.gname = ''
    archive.addfile(member, io.BytesIO(data))


def assemble(source_root, store, source_sha, output):
    if not re.fullmatch(r'[0-9a-f]{40}', source_sha):
        raise ValueError('Source SHA must be an exact forty-character commit ID')
    if output.exists() and any(output.iterdir()):
        raise ValueError('Delivery output must be empty')
    output.mkdir(parents=True, exist_ok=True)

    ownership_path = source_root / 'release/package-ownership.json'
    validated = validate(store, ownership_path)
    if validated['version'] != '0.6.5' or validated['archive_count'] != 26:
        raise ValueError('Unexpected package version or archive count')

    store_files = sorted(store.iterdir(), key=lambda path: path.name)
    if len(store_files) != 53:
        raise ValueError('Expected exactly twenty-six archives, sidecars and one manifest')
    total_bytes = 0
    package_payloads = []
    for path in store_files:
        payload = read_regular(path, MAX_FILE_BYTES)
        total_bytes += len(payload)
        if total_bytes > MAX_TOTAL_BYTES:
            raise ValueError('Package delivery exceeds total capacity')
        package_payloads.append((f'packages/{path.name}', payload))
    license_payload = read_regular(source_root / 'LICENSE', MAX_METADATA_BYTES)

    archive_path = output / ARCHIVE_NAME
    with archive_path.open('wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0, compresslevel=9) as compressed:
            with tarfile.open(fileobj=compressed, mode='w', format=tarfile.PAX_FORMAT) as archive:
                for name, payload in package_payloads:
                    add_tar_member(archive, name, payload)
                add_tar_member(archive, 'LICENSE', license_payload)
    archive_payload = read_regular(archive_path, MAX_TOTAL_BYTES)
    release_files = [{'name': ARCHIVE_NAME, 'bytes': len(archive_payload), 'sha256': digest(archive_payload)}]

    provenance = {
        'schema': 1,
        'source_repository': 'Dockpipe-Industries/dorkpipe',
        'source_sha': source_sha,
        'version': validated['version'],
        'platform': 'linux-amd64',
        'package_count': validated['archive_count'],
        'package_ownership_sha256': digest(read_regular(ownership_path, MAX_METADATA_BYTES)),
        'dependency_lock_sha256': digest(read_regular(source_root / 'release/dependencies.lock.json', MAX_METADATA_BYTES)),
        'sdk_source_lock_sha256': digest(read_regular(source_root / 'release/sdk-source.lock.json', MAX_METADATA_BYTES)),
        'toolchain_lock_sha256': digest(read_regular(source_root / 'release/toolchains.lock.json', MAX_METADATA_BYTES)),
        'files': sorted(release_files, key=lambda entry: entry['name']),
    }
    provenance_path = output / 'delivery-provenance.json'
    provenance_path.write_bytes(canonical_json(provenance))
    release_files.append({'name': provenance_path.name, 'bytes': provenance_path.stat().st_size,
                          'sha256': digest(provenance_path.read_bytes())})
    sums = ''.join(f"{entry['sha256']}  {entry['name']}\n" for entry in sorted(release_files, key=lambda item: item['name']))
    (output / 'SHA256SUMS').write_text(sums)
    print(f'Frozen {validated["archive_count"]} packages for {source_sha}: {output}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, required=True)
    parser.add_argument('--store', type=Path, required=True)
    parser.add_argument('--source-sha', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    assemble(args.source_root, args.store, args.source_sha, args.output)


if __name__ == '__main__':
    main()
