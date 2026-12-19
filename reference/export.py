import json, os, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path


def get(path):
    return ET.fromstring(
        urllib.request.urlopen(
            urllib.request.Request(
                os.environ["SERVER_URL"] + "/library/sections" + path,
                headers={"X-Plex-Token": os.environ["PLEX_TOKEN"]}
                if os.getenv("PLEX_TOKEN")
                else {},
            ),
            timeout=15,
        ).read()
    )


section = next(x.attrib["key"] for x in get("") if x.attrib["title"] == "Movies")
inventory = {
    item.attrib["ratingKey"]: Path(item.find("Media/Part").attrib["file"]).name
    for item in get("/" + section + "/all").findall("Video")
}
Path("/client/result.json").write_text(json.dumps(inventory))
