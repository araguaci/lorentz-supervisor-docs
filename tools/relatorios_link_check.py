#!/usr/bin/env python3
"""Verifica links Markdown (.md) em docs/relatorios e reporta alvos inexistentes."""
import re
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DOCS = os.path.join(ROOT, 'docs', 'relatorios')

link_re = re.compile(r"\[[^\]]+\]\(([^)]+\.md)\)")

def resolve_path(base_dir, target):
    # ignore external links
    if target.startswith('http://') or target.startswith('https://'):
        return target
    # strip anchors and queries
    target = target.split('#')[0].split('?')[0]
    if os.path.isabs(target):
        return os.path.normpath(os.path.join(ROOT, target.lstrip('/')))
    return os.path.normpath(os.path.join(base_dir, target))

def check():
    broken = []
    for root, _, files in os.walk(DOCS):
        for f in files:
            if not f.lower().endswith('.md'):
                continue
            path = os.path.join(root, f)
            relpath = os.path.relpath(path, ROOT)
            with open(path, 'r', encoding='utf-8') as fh:
                txt = fh.read()
            for m in link_re.finditer(txt):
                target = m.group(1).strip()
                resolved = resolve_path(os.path.dirname(path), target)
                # if external, skip
                if resolved.startswith('http'):
                    continue
                if not os.path.exists(resolved):
                    broken.append((relpath.replace('\\','/'), target, os.path.relpath(resolved, ROOT).replace('\\','/')))
    if broken:
        print('Broken links found:')
        for src, targ, resolved in broken:
            print(f'- {src} -> {targ} (resolved: {resolved})')
        return 2
    print('No broken .md links detected in docs/relatorios')
    return 0

if __name__ == '__main__':
    sys.exit(check())
