"""check_no_instances.py -- keep this term's assessment instances out of the public repository.

Everything in this repository is public by design: solutions, the instructor guide, rubrics, variant recipes and
oral-defense recipes. The one thing an instructor keeps private is the set of instances made from the recipes for
the current term. This check fails if one is committed by mistake. It flags:

  - a file whose name contains "_instance_";
  - a .tex file containing \\begin{heldinstance};
  - a .md file containing the HTML comment marker "heldinstance" (written <!-- heldinstance -->).

Names with instructor, rubric, recipe, variant, oral or solution in them are never flagged for their name alone.

Usage:
  python3 tools/check_no_instances.py [ROOT]     scan ROOT (default: the repository root); exit 1 if anything is flagged
  python3 tools/check_no_instances.py --selftest plant controls in a scratch folder; exit 1 unless the planted
                                                 instances are flagged and the allowed files are not
Python 3 standard library only. Released under the MIT License, with the rest of this repository.
"""
import os
import re
import sys
import tempfile

TEX_MARK = re.compile(r'\\begin\{heldinstance\}')
MD_MARK = re.compile(r'<!--\s*heldinstance\s*-->')
NAME_MARK = '_instance_'
SKIP_DIRS = {'.git', '_site', 'node_modules'}


def scan(root):
    """Return a list of (path, reason) for every flagged file under root."""
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, root)
            if NAME_MARK in name.lower():
                hits.append((rel, f'file name contains "{NAME_MARK}"'))
                continue
            ext = os.path.splitext(name)[1].lower()
            if ext not in ('.tex', '.md'):
                continue
            try:
                text = open(path, encoding='utf8', errors='replace').read()
            except OSError:
                continue
            if ext == '.tex' and TEX_MARK.search(text):
                hits.append((rel, 'held-instance environment in a .tex file'))
            if ext == '.md' and MD_MARK.search(text):
                hits.append((rel, 'held-instance marker in a .md file'))
    return hits


def selftest():
    with tempfile.TemporaryDirectory() as d:
        planted = {
            'instructors/ch03_instance_fall2027.md': 'Exercise 3.3 with p = 1.1\n',
            'instructors/quiz.tex': 'x\n\\begin{heldinstance}\nq(p) = sin(2p^2)\n\\end{heldinstance}\n',
            'instructors/oral_questions.md': '<!-- heldinstance -->\nThis term: m = 23.\n',
        }
        allowed = {
            'instructors/ch03_instructor_guide.md': 'Variant recipe, rubric, oral defense.\n',
            'instructors/checks/ch03_recipes.py': 'print("recipe")\n',
            'students/ch03_open_solutions.md': 'Solution.\n',
            'instructors/rubric_variant_oral_solution.md': 'Allowed names.\n',
        }
        for rel, text in {**planted, **allowed}.items():
            os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
            with open(os.path.join(d, rel), 'w', encoding='utf8') as f:
                f.write(text)
        flagged = {os.path.normpath(p) for p, _ in scan(d)}
        want = {os.path.normpath(p) for p in planted}
        ok = flagged == want
        for p in sorted(want):
            print(f"{'OK  ' if p in flagged else 'FAIL'} planted instance flagged: {p}")
        for p in sorted(allowed):
            print(f"{'OK  ' if os.path.normpath(p) not in flagged else 'FAIL'} allowed file not flagged: {p}")
        print('self-test', 'passed' if ok else 'FAILED')
        return 0 if ok else 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        return selftest()
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    hits = scan(root)
    for rel, why in hits:
        print(f'FLAGGED {rel}: {why}')
    print(f'{len(hits)} file(s) flagged')
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main())
