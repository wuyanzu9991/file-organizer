# File Organizer

Tidy a messy folder in one command. Files are sorted into category
subfolders — Images, Documents, Audio, Video, Archives, Code, Other —
based on their extension. Pure Python standard library, no dependencies.

## Features

- Sorts by file type, or by year-month with `--by-date`
- `--dry-run` previews every move before anything is touched
- Never overwrites: name clashes automatically get a numeric suffix
- Skips hidden files and subfolders
- Unit tests included

## Quick Start

```bash
git clone https://github.com/wuyanzu9991/file-organizer.git
cd file-organizer

# Preview first — nothing is moved
python organizer.py ~/Downloads --dry-run

# Actually organize
python organizer.py ~/Downloads

# Or group by month instead of type
python organizer.py ~/Downloads --by-date
```

## Example

```
Moved: IMG_2041.jpg -> Images/IMG_2041.jpg
Moved: invoice.pdf -> Documents/invoice.pdf
Moved: lecture.mp4 -> Video/lecture.mp4
3 file(s) organized.
```

## Tests

```bash
python -m pytest test_organizer.py -v
```

## License

MIT
