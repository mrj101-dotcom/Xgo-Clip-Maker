#!/usr/bin/env python3
"""Garland Clip Maker — clip-note tool (v1.3.2).

Saves *clip notes* (title, game, timestamp, rating, note) as JSON on the
buyer's own computer. Standard library only, no internet, no platform API.

Demo / educational only:
- These are notes about stream moments, NOT real video clips. This tool
  does not record, download, play or upload video.
- It does not connect to Twitch, YouTube, Kick or any platform, and it
  needs no account, key or login. Real video clips must be made with the
  platform's own clip button and the buyer's own account.
- Notes are stored in a plain local JSON file (default: clips.json next to
  this script, or the path given with --file). Anyone with the file can
  read the notes, so do not put passwords or private details in them.

Usage:
    python3 clips.py add --title "Impossible clutch" --game "Friday games" --time 01:23:45 --rating 5 --note "Chat went wild!"
    python3 clips.py list
    python3 clips.py list --search clutch
    python3 clips.py list --sort rating
    python3 clips.py show 1
    python3 clips.py delete 1
    python3 clips.py export clips-backup.json
    python3 clips.py --version
"""

import argparse
import json
import os
import re
import sys

VERSION = "1.3.2"
DEFAULT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips.json")
TIME_RE = re.compile(r"^(\d{1,2}):([0-5]\d)(?::([0-5]\d))?$")


def load_clips(path):
    """Return the list of clip notes stored in *path* (empty list if none)."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise ValueError("clip file is not a list: %s" % path)
    return data


def save_clips(path, clips):
    """Write *clips* to *path* as indented JSON."""
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(clips, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def valid_time(value):
    """True for an empty timestamp or HH:MM:SS / MM:SS with valid ranges."""
    if not value:
        return True
    m = TIME_RE.match(value.strip())
    if not m:
        return False
    if m.group(3) is not None:
        return int(m.group(1)) <= 23
    return True


def cmd_add(args):
    title = args.title.strip()
    if not title:
        print("error: --title is required and must not be blank.", file=sys.stderr)
        return 2
    if len(title) > 80:
        print("error: title must be 80 characters or fewer.", file=sys.stderr)
        return 2
    if args.rating < 1 or args.rating > 5:
        print("error: --rating must be between 1 and 5.", file=sys.stderr)
        return 2
    if not valid_time(args.time or ""):
        print("error: --time must look like HH:MM:SS or MM:SS, e.g. 01:23:45.",
              file=sys.stderr)
        return 2
    clips = load_clips(args.file)
    clip = {
        "id": len(clips) + 1,
        "title": title,
        "game": (args.game or "").strip(),
        "time": (args.time or "").strip(),
        "rating": args.rating,
        "note": (args.note or "").strip(),
    }
    clips.append(clip)
    save_clips(args.file, clips)
    print("Saved clip note #%d: %s" % (clip["id"], clip["title"]))
    print("Note: this is a text note only — no video was recorded or saved.")
    return 0


def cmd_list(args):
    clips = load_clips(args.file)
    if args.search:
        needle = args.search.lower()
        clips = [c for c in clips
                 if needle in (c.get("title", "") + " " + c.get("game", "")
                               + " " + c.get("note", "")).lower()]
    if args.sort == "rating":
        clips = sorted(clips, key=lambda c: c.get("rating", 0), reverse=True)
    elif args.sort == "title":
        clips = sorted(clips, key=lambda c: c.get("title", "").lower())
    if not clips:
        print("No clip notes saved yet." if not args.search
              else "No clip notes match %r." % args.search)
        return 0
    for clip in clips:
        stars = "*" * int(clip.get("rating", 0)) + "-" * (5 - int(clip.get("rating", 0)))
        bits = ["#%d" % clip.get("id", "?"), clip.get("title", "")]
        if clip.get("game"):
            bits.append("(%s)" % clip["game"])
        if clip.get("time"):
            bits.append("at " + clip["time"])
        print(" ".join(bits) + "  [%s]" % stars)
        if clip.get("note"):
            print("    " + clip["note"])
    print("%d clip note(s) — text notes only, no video." % len(clips))
    return 0


def cmd_show(args):
    clips = load_clips(args.file)
    for clip in clips:
        if clip.get("id") == args.clip_id:
            print(json.dumps(clip, indent=2, ensure_ascii=False))
            return 0
    print("error: no clip note with id %d." % args.clip_id, file=sys.stderr)
    return 1


def cmd_delete(args):
    clips = load_clips(args.file)
    kept = [c for c in clips if c.get("id") != args.clip_id]
    if len(kept) == len(clips):
        print("error: no clip note with id %d." % args.clip_id, file=sys.stderr)
        return 1
    for i, clip in enumerate(kept, start=1):
        clip["id"] = i
    save_clips(args.file, kept)
    print("Deleted clip note #%d. %d clip note(s) left." % (args.clip_id, len(kept)))
    return 0


def cmd_export(args):
    clips = load_clips(args.file)
    save_clips(args.output, clips)
    print("Exported %d clip note(s) to %s" % (len(clips), args.output))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="clips.py",
        description="Garland Clip Maker v%s — demo clip-note tool. "
                    "Text notes only; no real video, no platform API." % VERSION)
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    parser.add_argument("--file", default=DEFAULT_FILE,
                        help="clip-notes JSON file (default: clips.json next to this script)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="save a new clip note")
    p_add.add_argument("--title", required=True, help="moment title (required, max 80 chars)")
    p_add.add_argument("--game", default="", help="game / stream name")
    p_add.add_argument("--time", default="", help="timestamp, HH:MM:SS or MM:SS")
    p_add.add_argument("--rating", type=int, default=5, help="1-5 stars (default 5)")
    p_add.add_argument("--note", default="", help="what happened")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list saved clip notes")
    p_list.add_argument("--search", default="", help="filter by word in title, game or note")
    p_list.add_argument("--sort", choices=["newest", "rating", "title"], default="newest",
                        help="sort order (default: newest)")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser("show", help="show one clip note as JSON")
    p_show.add_argument("clip_id", type=int, help="clip note number")
    p_show.set_defaults(func=cmd_show)

    p_del = sub.add_parser("delete", help="delete one clip note")
    p_del.add_argument("clip_id", type=int, help="clip note number")
    p_del.set_defaults(func=cmd_delete)

    p_exp = sub.add_parser("export", help="copy clip notes to another JSON file")
    p_exp.add_argument("output", help="destination JSON file")
    p_exp.set_defaults(func=cmd_export)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ValueError, json.JSONDecodeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    except OSError as exc:
        print("error: cannot read/write clip file: %s" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
