"""Tests for File Organizer."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from organizer import category_for, organize, plan_moves, unique_destination


def test_category_for():
    assert category_for("photo.JPG") == "Images"
    assert category_for("report.pdf") == "Documents"
    assert category_for("song.mp3") == "Audio"
    assert category_for("clip.mkv") == "Video"
    assert category_for("backup.zip") == "Archives"
    assert category_for("script.py") == "Code"
    assert category_for("mystery.xyz") == "Other"


def test_unique_destination_avoids_overwrite(tmp_path):
    existing = tmp_path / "a.txt"
    existing.write_text("old")
    dest = unique_destination(str(tmp_path), "a.txt")
    assert dest.endswith("a (1).txt")


def test_plan_and_organize(tmp_path):
    (tmp_path / "photo.png").write_bytes(b"fake-image")
    (tmp_path / "notes.txt").write_text("hello")
    moves = plan_moves(str(tmp_path))
    assert len(moves) == 2
    count = organize(str(tmp_path))
    assert count == 2
    assert (tmp_path / "Images" / "photo.png").exists()
    assert (tmp_path / "Documents" / "notes.txt").exists()


def test_dry_run_changes_nothing(tmp_path):
    (tmp_path / "photo.png").write_bytes(b"fake-image")
    organize(str(tmp_path), dry_run=True)
    assert (tmp_path / "photo.png").exists()
    assert not (tmp_path / "Images").exists()
