"""Fetch total views for each channel from the YouTube Data API and append today's entry."""
import json, os, urllib.request
from datetime import datetime, timedelta, timezone

KEY = os.environ["YT_API_KEY"]
IDS = [
    "UCQmExrNI2GxiaF70wDxTZiQ",  # Chatting Zone
    "UCIw5WKH5-Fy7EikGjFUwT5w",  # Twitches
    "UC_8qXYBmhnOJdpWFlvFWqqg",  # Memeless
]

url = ("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&id="
       + ",".join(IDS) + "&key=" + KEY)
items = {i["id"]: i for i in json.load(urllib.request.urlopen(url))["items"]}
missing = [i for i in IDS if i not in items]
if missing:
    raise SystemExit("Channels not returned by API: %s" % missing)

views = [int(items[i]["statistics"]["viewCount"]) for i in IDS]
names = [items[i]["snippet"]["title"] for i in IDS]

ist = timezone(timedelta(hours=5, minutes=30))
today = datetime.now(ist).strftime("%Y-%m-%d")

with open("history.json") as f:
    h = json.load(f)
h["names"] = names
h["entries"] = [e for e in h["entries"] if e["date"] != today]  # one entry per day
h["entries"].append({"date": today, "v": views})
h["entries"].sort(key=lambda e: e["date"])
h["updated"] = datetime.now(ist).isoformat(timespec="minutes")

with open("history.json", "w") as f:
    json.dump(h, f, indent=2)
print("Saved", today, views)
