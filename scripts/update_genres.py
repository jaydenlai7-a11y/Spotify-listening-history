"""Looks up genres on MusicBrainz for artists in artists.json that are not yet in genres.json."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

UA = "SpotifyListeningHistory/1.0 (https://github.com/jaydenlai7-a11y/Spotify-listening-history)"
JUNK = re.compile(r"^(seen live|favou?rites?|albums i own)$", re.I)


class Transient(Exception):
    pass


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(data.items(), key=lambda kv: kv[0].lower())), f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def esc(s):
    return re.sub(r'([+\-&|!(){}\[\]^"~*?:\\/])', r"\\\1", s)


def fetch(req):
    for attempt in range(6):
        wait = min(15 * 2 ** attempt, 120)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
            ra = e.headers.get("Retry-After")
            if ra and ra.isdigit():
                wait = max(wait, int(ra))
            print(f"  HTTP {e.code}, waiting {wait}s (attempt {attempt + 1}/6)", flush=True)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            print(f"  network error: {e}, waiting {wait}s (attempt {attempt + 1}/6)", flush=True)
        time.sleep(wait)
    raise RuntimeError("MusicBrainz kept failing")


def lookup(name):
    q = urllib.parse.urlencode({"fmt": "json", "limit": 3, "query": 'artist:"%s"' % esc(name)})
    req = urllib.request.Request("https://musicbrainz.org/ws/2/artist/?" + q, headers={"User-Agent": UA})
    artists = fetch(req).get("artists", [])
    hit = next((a for a in artists if a.get("score", 0) >= 90 and a["name"].lower() == name.lower()), None)
    if not hit:
        return []
    tags = [t for t in hit.get("tags", []) if t.get("count", 0) > 0 and not JUNK.match(t["name"])]
    tags.sort(key=lambda t: -t["count"])
    return [t["name"].lower() for t in tags[:3]]


def main():
    artists = load("artists.json", [])
    genres = load("genres.json", {})
    todo = [a for a in artists if a not in genres]
    print(f"{len(todo)} artists to look up ({len(genres)} already known)", flush=True)
    fails = 0
    for i, name in enumerate(todo, 1):
        try:
            genres[name] = lookup(name)
            fails = 0
            print(f"[{i}/{len(todo)}] {name}: {genres[name]}", flush=True)
        except Exception as e:
            fails += 1
            print(f"[{i}/{len(todo)}] {name}: FAILED ({e})", flush=True)
            if fails >= 3:
                print("Three failures in a row. Stopping; progress is saved, run again later.", flush=True)
                save("genres.json", genres)
                sys.exit(1)
        if i % 25 == 0:
            save("genres.json", genres)
        time.sleep(1.1)
    save("genres.json", genres)
    print("Done")


main()
