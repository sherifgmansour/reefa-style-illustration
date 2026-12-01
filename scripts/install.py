#!/usr/bin/env python3
"""Install this portable skill as a symlink; never overwrite another skill."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--agent', choices=['codex', 'claude', 'both'], default='both')
parser.add_argument('--home', type=Path, default=Path.home(), help='Home directory; override for an isolated installation')
args = parser.parse_args()
source = Path(__file__).resolve().parents[1]
agents = ['codex', 'claude'] if args.agent == 'both' else [args.agent]
targets = [args.home / ('.'+agent) / 'skills' / 'reefa-style-illustration' for agent in agents]
for target in targets:
    if target.exists() or target.is_symlink():
        if target.resolve() != source:
            raise SystemExit(f'Refusing to replace existing path: {target}')
for target in targets:
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.is_symlink():
        target.symlink_to(source, target_is_directory=True)
    print(f'{target} -> {source}')
