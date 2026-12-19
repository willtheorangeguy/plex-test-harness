import json, os, time, urllib.request as http, urllib.parse as url
from pathlib import Path

root = os.environ["SERVER_URL"]
client = Path("/client")
headers = {"X-Plex-Token": os.environ["PLEX_TOKEN"]} if os.getenv("PLEX_TOKEN") else {}


def call(path, data=None, method=None):
    req = http.Request(
        root + path,
        None if data is None else json.dumps(data).encode(),
        {"Content-Type": "application/json", **headers},
        method=method,
    )
    with http.urlopen(req, timeout=10) as response:
        b = response.read()
        return json.loads(b) if b.startswith((b"{", b"[")) else b


def wait(label, fn, seconds=180):
    deadline = time.monotonic() + seconds
    error = "empty"
    while time.monotonic() < deadline:
        try:
            value = fn()
            if value:
                return value
        except Exception as e:
            error = type(e).__name__ + str(getattr(e, "code", ""))
        time.sleep(2)
    raise SystemExit(label + " failed " + error)


def save(expected, token=""):
    (client / "input.json").write_text(json.dumps(dict(expected=expected, token=token)))


import xml.etree.ElementTree as ET


def xml(path):
    return ET.fromstring(call(path))


(client / "version").write_text(
    wait("bootstrap", lambda: xml("/identity").get("version"))
)
sections = "/library/sections"


def library():
    return next(
        (s.get("key") for s in xml(sections) if s.get("title") == "Movies"), None
    )


if not library():
    call(
        sections
        + "?"
        + url.urlencode(
            dict(
                name="Movies",
                type="movie",
                agent="tv.plex.agents.movie",
                scanner="Plex Movie",
                language="en-US",
                location="/media/Movies",
            )
        ),
        method="POST",
    )
key = wait("bootstrap Movies", library)
path = sections + "/" + key
call(path + "/refresh")


def indexed():
    rows = {
        v.get("ratingKey"): Path(v.find(".//Part").get("file")).name
        for v in xml(path + "/all").findall("Video")
    }
    if sorted(rows.values()) == sorted(
        Path(p).name for p in json.load(open("/manifest.json"))
    ):
        return rows


save(wait("missing fixtures", indexed, 300))
