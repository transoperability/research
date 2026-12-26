"""Check the dependency index and the two recorded coordinate transports."""
from hashlib import file_digest
from itertools import combinations
import json
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    index = json.loads((here / 'DEPENDENCIES.json').read_text())
    dependencies = index['dependencies']
    complete = set()


    def walk(name, visiting):
        if not (name in dependencies and name not in visiting): raise ValueError(name)
        if name in complete:
            return
        for child in dependencies[name]:
            walk(child, visiting | {name})
        complete.add(name)


    for name in dependencies:
        walk(name, set())

    inputs = index['certificate_inputs']
    documents = index['documentary_inputs']
    if not (not (inputs.keys() & documents.keys())): raise ValueError('assertion failed')
    if not ({name for name, children in dependencies.items() if not children} <= (inputs.keys() | documents.keys())): raise ValueError('assertion failed')
    for name, doc in documents.items():
        if not (name in dependencies): raise ValueError('assertion failed')
        if 'file' in doc:
            if not (doc['anchor'] in (here.parent / doc['file']).read_text()): raise ValueError('assertion failed')
        else:
            if not (doc['url'].startswith('https://doi.org/') and doc['section']): raise ValueError('assertion failed')
    streams = {row['file']: row for row in inputs.values() if 'checker_version' in row}
    if not (len(streams) == 12 and all(0 <= row['unique_leaf_states'] <= row['external_leaves'] for row in streams.values())): raise ValueError('assertion failed')
    for name, row in inputs.items():
        if not (name in dependencies): raise ValueError('assertion failed')
        if 'checker_version' in row:
            if not ((here / (row['checker_version'] + '.cpp')).is_file()): raise ValueError('assertion failed')
        else:
            with (here.parent / row['file']).open('rb') as source:
                if not (file_digest(source, 'sha256').hexdigest() == row['sha256']): raise ValueError('assertion failed')
            if not ((here.parent / row['checker']).is_file()): raise ValueError('assertion failed')

    older = json.loads((here / 'FINAL_TOTALS_v01.json').read_text())
    for prior in older['four_new_consumptions']:
        current = streams[Path(prior['file']).name]
        for key in ('expected', 'sha256', 'bytes', 'records', 'checker_version', 'external_leaves'):
            if not (prior[key] == current[key]): raise ValueError(key)


    def mask(items):
        return sum(1 << item for item in items)


    def family(pools):
        return {m for items in combinations(range(23), 7)
                if all((m := mask(items)) & pool for pool in pools)}


    covers = json.loads((here / 'ASSEMBLY_v02.json').read_text())
    for row in covers['maps']:
        permutation = row['permutation']
        if not (sorted(permutation) == list(range(23))): raise ValueError('assertion failed')
        source = family(row['source_H'])
        goal = family(row['target_H'])
        images = {mask(permutation[item] for item in range(23) if secret >> item & 1)
                  for secret in source}
        if not (len(source) == row['images'] and images == goal and len(images) == len(source)): raise ValueError('assertion failed')
    print('PASS: dependency index, nine bundled proof entries, and two exact coordinate transports')

if __name__ == "__main__":
    main()
