"""Host a day's finished videos where Metricool can download them, without bloating the repo.

  python3 lib/publish.py 2026-12-14 stories/<id1> stories/<id2> ...

Pushes an orphan branch `media-<date>` holding only <date>_<n>_<slug>.mp4 files (no history),
prints a public raw URL for each, and deletes media branches older than 2 days
(once deleted, GitHub drops the files, so the repo stays small).
"""
import datetime, json, os, shutil, subprocess, sys, tempfile, urllib.request

LIB = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(LIB)
CFG = json.load(open(os.path.join(REPO, "ops", "config.json")))


def git(*a, cwd=REPO, check=True):
    return subprocess.run(["git", *a], cwd=cwd, check=check, capture_output=True, text=True)


def push(cwd, *refs):
    for attempt in range(4):
        r = subprocess.run(["git", "-c", "push.negotiate=true", "push", *refs], cwd=cwd, capture_output=True, text=True)
        if r.returncode == 0:
            return r
        print(r.stderr[-500:])
        import time
        time.sleep(2 ** (attempt + 1))
    raise SystemExit("push failed")


def main(date, dirs):
    branch = f"media-{date}"
    tmp = tempfile.mkdtemp()
    work = os.path.join(tmp, "m")
    git("init", "-q", "-b", branch, work, cwd=tmp)
    git("remote", "add", "origin", f"https://github.com/{CFG['repo']}", cwd=work)
    urls = {}
    for n, d in enumerate(dirs, 1):
        d = os.path.abspath(d)
        slug = os.path.basename(d)
        name = f"{date}_{n}_{slug}.mp4"
        shutil.copy(os.path.join(d, "video.mp4"), os.path.join(work, name))
        urls[d] = f"https://raw.githubusercontent.com/{CFG['repo']}/{branch}/{name}"
    git("add", "-A", cwd=work)
    git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m", f"Videos for {date}", cwd=work)
    push(work, "-f", "origin", f"{branch}:{branch}")
    # verify each URL serves the file
    for d, u in urls.items():
        req = urllib.request.Request(u, method="HEAD")
        size = int(urllib.request.urlopen(req, timeout=60).headers.get("content-length", 0))
        if size < 1_000_000:
            raise SystemExit(f"{u} is not serving the video yet")
        print(u)
    # clean up old media branches
    heads = git("ls-remote", "--heads", "origin", "media-*").stdout.split()
    cutoff = (datetime.date.fromisoformat(date) - datetime.timedelta(days=2)).isoformat()
    for ref in heads[1::2]:
        b = ref.replace("refs/heads/", "")
        if b.startswith("media-") and b[6:] < cutoff:
            r = git("push", "origin", "--delete", b, check=False)
            print("deleted old", b, "" if r.returncode == 0 else r.stderr[-200:])
    shutil.rmtree(tmp, ignore_errors=True)
    json.dump({os.path.basename(k): v for k, v in urls.items()}, open(os.path.join(REPO, "ops", f"media-{date}.json"), "w"), indent=1)
    return urls


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
