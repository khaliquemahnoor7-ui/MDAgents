# watch.py  (put next to demo.py)
# Usage:  python watch.py          (needs $env:LLM_API_KEY set, like demo.py --real)
import contextlib, dataclasses, io, shutil, sys, time, traceback
from pathlib import Path

import demo

INBOX, OUTBOX, DONE, FAILED = (Path(p) for p in ("inbox", "outbox", "done", "failed"))
POLL_SECONDS = 2.0
LEVELS_SEEN = []  # filled by the tap below


def install_level_tap():
    """Record the level every time AgentTeam.route is called."""
    cls = next(getattr(m, "AgentTeam") for m in list(sys.modules.values())
               if m is not None and hasattr(m, "AgentTeam"))
    original = cls.route

    def route(self, case, level=None, *args, **kwargs):
        LEVELS_SEEN.append(str(level))
        return original(self, case, level=level, *args, **kwargs)

    cls.route = route


TRIAGE_QUESTION = " Which level of care does this patient need, and why?"
TRIAGE_OPTIONS = {
    "A": "Emergency care now",
    "B": "Urgent same-day clinical review",
    "C": "Routine outpatient follow-up",
}


def make_item(template, cid, text):
    """Build a demo case in the same shape as demo.QUESTIONS entries.

    Requires: template is a (case_id, question, options) tuple; cid and text
        are non-blank strings.
    Ensures: returns (cid, text + triage question, triage options), so the
        sample case's own answer options are never reused for a new case.
    Raises: TypeError if template is not a 3-tuple.
    """
    if not isinstance(template, tuple) or len(template) != 3:
        raise TypeError("demo.QUESTIONS entries must be (id, question, options)")
    return (cid, text.rstrip() + TRIAGE_QUESTION, dict(TRIAGE_OPTIONS))


def process(path: Path, template):
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if not text:
        raise ValueError("file is empty")
    demo.QUESTIONS = [make_item(template, path.stem, text)]
    LEVELS_SEEN.clear()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        demo.run_real()
    level = ", ".join(LEVELS_SEEN) if LEVELS_SEEN else "(not recorded)"
    return f"Case: {path.stem}\nLevel chosen by the model: {level}\n\n{buf.getvalue()}"


def main():
    for d in (INBOX, OUTBOX, DONE, FAILED):
        d.mkdir(exist_ok=True)
    install_level_tap()
    template = demo.QUESTIONS[0]
    print(f"Watching {INBOX.resolve()} - drop a .txt case file there. Ctrl+C to stop.")
    try:
        while True:
            for path in sorted(INBOX.glob("*.txt")):
                if time.time() - path.stat().st_mtime < 1.0:
                    continue  # still being written
                print(f"[{time.strftime('%H:%M:%S')}] processing {path.name} ...")
                result, err = None, ""
                for attempt in range(1, 4):
                    try:
                        result = process(path, template)
                        break
                    except Exception:
                        err = traceback.format_exc()
                        if "429" in err or "rate" in err.lower():
                            print(f"  rate-limited, waiting 60s (attempt {attempt}/3)...")
                            time.sleep(60)
                        else:
                            break
                if result is not None:
                    (OUTBOX / f"{path.stem}.result.txt").write_text(result, encoding="utf-8")
                    shutil.move(str(path), DONE / path.name)
                    print(result)
                    print(f"  -> outbox/{path.stem}.result.txt")
                else:
                    (OUTBOX / f"{path.stem}.error.txt").write_text(err, encoding="utf-8")
                    shutil.move(str(path), FAILED / path.name)
                    print(f"  FAILED: see outbox/{path.stem}.error.txt")
            time.sleep(POLL_SECONDS)
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()