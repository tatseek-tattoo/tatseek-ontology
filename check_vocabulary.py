#!/usr/bin/env python3
"""Check the portable export's codes and hierarchy. Python 3.9+, no packages.

This is a semantic integrity check, not a general JSON Schema implementation.
Use vocabulary.schema.json with a Draft 2020-12 validator for schema validation.
"""
import json
import sys
from pathlib import Path

def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('vocabulary.json')
    data = json.loads(path.read_text(encoding='utf-8'))
    errors = []
    axes = data.get('axes')
    if data.get('format_version') != '1.0' or not isinstance(axes, dict) or not axes:
        raise SystemExit('Expected a format_version 1.0 portable vocabulary with axes')
    count = 0
    for axis, terms in axes.items():
        if not isinstance(terms, list):
            errors.append(axis + ': expected a term array')
            continue
        index = {}
        for term in terms:
            if not isinstance(term, dict) or not isinstance(term.get('slug'), str) or not term['slug'] or not isinstance(term.get('name'), str) or not term['name']:
                errors.append(axis + ': term needs nonempty string slug and name')
                continue
            slug = term['slug']
            if slug in index:
                errors.append(axis + ': duplicate ' + slug)
            index[slug] = term
            count += 1
        for slug, term in index.items():
            parent = term.get('parent')
            if parent and parent not in index:
                errors.append(axis + ':' + slug + ': missing parent ' + parent)
            children = term.get('children', [])
            if not isinstance(children, list):
                errors.append(axis + ':' + slug + ': children must be an array')
                continue
            if len(children) != len(set(children)):
                errors.append(axis + ':' + slug + ': duplicate child')
            for child in children:
                if child not in index:
                    errors.append(axis + ':' + slug + ': missing child ' + child)
                elif index[child].get('parent') != slug:
                    errors.append(axis + ':' + child + ': parent disagrees with child list')
            visited, cursor = set(), slug
            while cursor in index:
                if cursor in visited:
                    errors.append(axis + ':' + slug + ': parent cycle')
                    break
                visited.add(cursor)
                cursor = index[cursor].get('parent')
    for axis, slugs in data.get('new_codes_without_photos', {}).items():
        known = {term.get('slug') for term in axes.get(axis, []) if isinstance(term, dict)}
        for slug in slugs:
            if slug not in known:
                errors.append(axis + ': missing valid new code ' + slug)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print('OK: {} axes, {} terms; unique codes, valid references, no parent cycles.'.format(len(axes), count))
    return 0

if __name__ == '__main__':
    sys.exit(main())
