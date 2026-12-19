"""Verify both notes offline. Only --rebuild-pdfs needs additional packages."""
import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
NOTES = ("finite", "odd")
# (n, k) and the reference upper bound in Shehadeh et al., Table 1.
REFERENCE = [(10,5,163), (11,5,180), (12,5,196), (13,5,213), (14,5,230),
             (15,5,249), (12,6,298), (14,6,351), (15,6,373), (12,7,430)]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def manifest(base):
    seen = set()
    for line in (base / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        h, name = line.split("  ")
        f = base / name
        require(re.fullmatch(r"[A-Za-z0-9_./-]+", name) and f.resolve() == f
                and base in f.parents and name not in seen, "Invalid entry " + name)
        require(sha256(f.read_bytes()).hexdigest() == h, "Hash mismatch for " + name)
        seen.add(name)
    return seen


def check_files():
    top = manifest(ROOT)
    needed = {".gitattributes", "README.md", "RECORDS.md", "DISCLOSURE.md",
              "CITATION.md", "RELEASE_NOTES.md", "verify.py", "LICENSE.md",
              "LICENSES/MIT.txt", "LICENSES/CC-BY-4.0.txt", "LICENSES/CC0-1.0.txt"}
    for note in NOTES:
        names = manifest(ROOT / note)
        expected = {"README.md", "verify.py", "expected.txt", "paper.pdf", "paper.typ", "style.typ"}
        if note == "finite":
            expected.add("appendix.py")
            expected.update(f"rulers/n{n}-k{k}.txt" for n,k,_ in REFERENCE)
        else:
            expected.add("n31.txt")
        require(names == expected, "Incomplete " + note + " manifest")
        needed.update(note + "/" + f for f in names | {"SHA256SUMS"})
    require(top == needed, "Unexpected root manifest")
    print("PASS", len(top), "file hashes")


def check_notes():
    for note in NOTES:
        folder = ROOT / note
        output = subprocess.run([sys.executable, "-I", "-B", "verify.py"], cwd=folder,
                                stdout=subprocess.PIPE, encoding="ascii", check=True).stdout
        require(output == (folder / "expected.txt").read_text(encoding="ascii"),
                "Unexpected output from " + note)
        print("PASS", note, "verifier and expected output")


def check_table():
    # Direct subtractions, independent of the finite checker's sums of gaps.
    records = (ROOT / "RECORDS.md").read_text(encoding="utf-8").splitlines()
    rows = marks = differences = 0
    for n,k,old in REFERENCE:
        name = f"finite/rulers/n{n}-k{k}.txt"
        head, *data = (ROOT / name).read_text(encoding="ascii").splitlines()
        family = [list(map(int, line.split())) for line in data]
        require(int(head) == len(family) == n, name)
        require(all(len(r) == k+1 and r[0] == 0 and sorted(set(r)) == r for r in family), name)
        distances = [y-x for r in family for x,y in combinations(r,2)]
        m = max(distances)
        total = sum(r[-1] for r in family)
        require(m < old and len(set(distances)) == len(distances) == n*k*(k+1)//2, name)
        values = (n,k,k+1,old,m,old-m,total,len(distances))
        line = "| " + " | ".join(map(str,values)) + " | [data](" + name + ") |"
        require(records.count(line) == 1, "Comparison mismatch for " + name)
        rows += n
        marks += n*(k+1)
        differences += len(distances)
    require((rows,marks,differences) == (128,833,2322), "Incorrect totals")
    print("PASS 10 comparisons, 128 rulers, 833 marks, 2322 within-family differences")


def rebuild():
    # Compile copies so the released PDFs and data are never overwritten.
    import typst
    with TemporaryDirectory() as tmp:
        for note in NOTES:
            src = ROOT / note
            dest = Path(tmp) / note
            for name in manifest(src):
                if name.endswith((".txt", ".typ", ".py")):
                    f = dest / name
                    f.parent.mkdir(exist_ok=True, parents=True)
                    f.write_bytes((src / name).read_bytes())
            if note == "finite":
                subprocess.run([sys.executable, "-B", "appendix.py"], cwd=dest, check=True)
            else:
                typst.compile(str(dest / "paper.typ"), output=str(dest / "paper.pdf"))
            require((src / "paper.pdf").read_bytes() == (dest / "paper.pdf").read_bytes(),
                    note + " PDF bytes differ. Check the font and typesetting environment.")
            print("PASS", note, "PDF rebuilt byte for byte")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild-pdfs", action="store_true",
                        help="also compare rebuilt PDFs using typst, reportlab and pypdf")
    args = parser.parse_args()
    check_files()
    check_notes()
    check_table()
    if args.rebuild_pdfs:
        rebuild()
    print("PASS both notes")
