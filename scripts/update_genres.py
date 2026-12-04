"""Looks up genres on MusicBrainz for artists in artists.json that are not yet in genres.json."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

UA = "SpotifyListeningHistory/1.0 (https://github.com/jaydenlai7-a11y/Spotify-listening-history)"
JUNK = re.compile(r"^(seen live|favou?rites?|albums i own)$", re.I)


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


def lookup(name):
    q = urllib.parse.urlencode({"fmt": "json", "limit": 3, "query": 'artist:"%s"' % esc(name)})
    req = urllib.request.Request("https://musicbrainz.org/ws/2/artist/?" + q, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                artists = json.load(r).get("artists", [])
            break
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except urllib.error.URLError:
            time.sleep(5)
    else:
        raise RuntimeError("MusicBrainz kept failing")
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
    print(f"{len(todo)} artists to look up ({len(genres)} already known)")
    try:
        for i, name in enumerate(todo, 1):
            genres[name] = lookup(name)
            print(f"[{i}/{len(todo)}] {name}: {genres[name]}")
            if i % 25 == 0:
                save("genres.json", genres)
            time.sleep(1.1)
    except Exception as e:
        print("Stopped:", e)
        save("genres.json", genres)
        sys.exit(1)
    save("genres.json", genres)
    print("Done")


main()
