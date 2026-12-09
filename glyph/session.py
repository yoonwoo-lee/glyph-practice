"""One study session: the feed of events and the files saved along the way."""

from __future__ import annotations

import json
import threading
import time
from pathlib import Path
from typing import List, Optional


def quarter_turn(at: List[float]) -> List[float]:
    """A place on the page picture, [x0, y0, x1, y1] each 0 to 1, after one quarter turn of the
    picture the way Rotate turns it (np.rot90: the top edge goes to the left)."""
    x0, y0, x1, y1 = at
    return [round(y0, 4), round(1.0 - x1, 4), round(y1, 4), round(1.0 - x0, 4)]


class Session:
    def __init__(self, root: Path) -> None:
        self.dir = Path(root) / time.strftime("%Y-%m-%d_%H%M%S")
        (self.dir / "looks").mkdir(parents=True, exist_ok=True)
        (self.dir / "snips").mkdir(parents=True, exist_ok=True)
        self._snips = 0
        self.started = time.time()
        self._events: List[dict] = []
        self._timings: List[dict] = []
        self._lock = threading.Lock()

    def add_event(self, kind: str, title: str, body: str = "", **meta) -> dict:
        with self._lock:
            event = {
                "id": len(self._events) + 1,
                "time": time.strftime("%H:%M:%S"),
                "at": int(time.time() - self.started),  # seconds into the session
                "kind": kind,
                "title": title,
                "body": body,
                "meta": meta,
            }
            self._events.append(event)
            snapshot = list(self._events)
        try:
            (self.dir / "events.json").write_text(json.dumps(snapshot, indent=2, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass
        return event

    def events_since(self, last_id: int = 0) -> List[dict]:
        with self._lock:
            return [e for e in self._events if e["id"] > last_id]

    def events_of(self, *kinds: str) -> List[dict]:
        with self._lock:
            return [e for e in self._events if e["kind"] in kinds]

    def turn_marks(self) -> None:
        """The page view was turned a quarter (Rotate): turn where each answered mark is with it."""
        with self._lock:
            for e in self._events:
                if e["meta"].get("at"):
                    e["meta"]["at"] = quarter_turn(e["meta"]["at"])
            snapshot = list(self._events)
        try:
            (self.dir / "events.json").write_text(json.dumps(snapshot, indent=2, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass

    def relabel_page(self, was: int, now: int) -> None:
        """Answers filed under page `was` belong to page `now` (the same sheet, told apart twice)."""
        with self._lock:
            for e in self._events:
                if e["meta"].get("page") == was:
                    e["meta"]["page"] = now
            snapshot = list(self._events)
        try:
            (self.dir / "events.json").write_text(json.dumps(snapshot, indent=2, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass

    def add_timing(self, row: dict) -> None:
        """One line per look in timings.jsonl: how long each step took."""
        with self._lock:
            self._timings.append(row)
        try:
            with open(self.dir / "timings.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")
        except OSError:
            pass

    def timings(self) -> List[dict]:
        with self._lock:
            return list(self._timings)

    def save_look(self, n: int, page_jpg: bytes, crop_jpg: Optional[bytes]) -> None:
        """Keep exactly what the vision model was shown, for debugging."""
        try:
            (self.dir / "looks" / f"{n:03d}_page.jpg").write_bytes(page_jpg)
            if crop_jpg:
                (self.dir / "looks" / f"{n:03d}_new_ink.jpg").write_bytes(crop_jpg)
        except OSError:
            pass

    def save_snip(self, jpg: bytes) -> Optional[int]:
        """A small picture of the paper around a mark, shown next to its answer."""
        with self._lock:
            self._snips += 1
            n = self._snips
        try:
            (self.dir / "snips" / f"{n}.jpg").write_bytes(jpg)
            return n
        except OSError:
            return None

    def snip_path(self, n: int) -> Path:
        return self.dir / "snips" / f"{int(n)}.jpg"

    def save_text(self, name: str, text: str) -> Path:
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return path
