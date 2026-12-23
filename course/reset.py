"""Put exercise notebooks back to how they were before you started.

Run these from the project folder (close the notebook in VS Code first):

    python course/reset.py --list                  show which notebooks you have changed
    python course/reset.py 01_variables_and_types  reset one notebook (any unique part of its name works)
    python course/reset.py --all                   reset every notebook you have changed

Nothing is lost: before a notebook is reset, your version is copied to course/my_attempts/, with the date and
time in its name. The untouched notebooks are stored in course/originals.zip.

For whoever maintains the course: after adding or regenerating notebooks, store their new originals with
    python course/reset.py --save-originals 12_senior_practice/01 ...
"""
import argparse
import shutil
import sys
import zipfile
from datetime import datetime
from pathlib import Path

COURSE = Path(__file__).resolve().parent
ORIGINALS = COURSE / "originals.zip"
ATTEMPTS = COURSE / "my_attempts"


def original_notebooks():
    """{"00_getting_started/01_how_python_and_notebooks_work.ipynb": bytes, ...} for every stored original."""
    with zipfile.ZipFile(ORIGINALS) as archive:
        return {name: archive.read(name) for name in archive.namelist() if name.endswith(".ipynb")}


def student_notebooks():
    """The exercise notebooks in the track folders, as paths relative to course/ written with '/'."""
    return sorted(p.relative_to(COURSE).as_posix() for p in COURSE.glob("[0-9][0-9]_*/*.ipynb"))


def changed(originals):
    return [name for name in student_notebooks()
            if name in originals and (COURSE / name).read_bytes() != originals[name]]


def find(fragment, names):
    fragment = fragment.replace("\\", "/").removeprefix("course/").removesuffix(".ipynb")
    matches = [n for n in names if fragment in n]
    exact = [n for n in matches if n.removesuffix(".ipynb").endswith(fragment)]
    if len(matches) == 1 or len(exact) == 1:
        return (exact or matches)[0]
    if not matches:
        sys.exit(f"No notebook matches '{fragment}'. Try --list, or copy part of the file name.")
    sys.exit(f"'{fragment}' matches several notebooks; be more specific:\n  " + "\n  ".join(matches))


def reset(name, originals):
    path = COURSE / name
    current = path.read_bytes() if path.exists() else None
    if current == originals[name]:
        print(f"Already original: {name}")
        return
    if current is not None:
        stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        backup = ATTEMPTS / Path(name).parent / f"{Path(name).stem}_{stamp}.ipynb"
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, backup)
        print(f"Saved your version to {backup.relative_to(COURSE.parent).as_posix()}")
    path.write_bytes(originals[name])
    print(f"Reset: {name}")


def save_originals(fragments):
    """Maintainers only: store the current version of these notebooks as their originals."""
    originals = original_notebooks() if ORIGINALS.exists() else {}
    for fragment in fragments:
        name = find(fragment, student_notebooks())
        originals[name] = (COURSE / name).read_bytes()
        print(f"Stored original: {name}")
    temporary = ORIGINALS.with_suffix(".tmp")
    with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(originals):
            archive.writestr(name, originals[name])
    temporary.replace(ORIGINALS)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("notebooks", nargs="*", help="notebooks to reset (part of the name is enough)")
    parser.add_argument("--list", action="store_true", help="show the notebooks you have changed")
    parser.add_argument("--all", action="store_true", help="reset every notebook you have changed")
    parser.add_argument("--save-originals", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.save_originals:
        return save_originals(args.notebooks)
    originals = original_notebooks()
    if args.list or not (args.all or args.notebooks):
        names = changed(originals)
        print("Notebooks you have changed:" if names else "All notebooks are as they started.")
        for name in names:
            print("  " + name)
        if not (args.all or args.notebooks):
            print("\nReset one with:  python course/reset.py <part of its name>   (or --all)")
        return
    for name in changed(originals) if args.all else [find(f, sorted(originals)) for f in args.notebooks]:
        reset(name, originals)
    print("\nIf the notebook is open in VS Code, close it and open it again to see the fresh copy.")


if __name__ == "__main__":
    main()
