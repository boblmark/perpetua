import sys, json, re
sys.path.insert(0, "/home/hatch/data/youtube")
from yt import api_call, channel_stats
from datetime import datetime, timezone, timedelta

now = datetime.now(timezone.utc)
cutoff = now - timedelta(hours=96)
r = api_call("GET", "/youtube/v3/channels", params={"part":"contentDetails","mine":"true"})
uploads = r["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
r2 = api_call("GET", "/youtube/v3/playlistItems", params={"part":"snippet","playlistId":uploads,"maxResults":25})
vids = [it["snippet"]["resourceId"]["videoId"] for it in r2["items"]]
r3 = api_call("GET", "/youtube/v3/videos", params={"part":"snippet,statistics,status,contentDetails","id":",".join(vids)})
def dur(s):
    m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:([\d.]+)S)?', s or '')
    if not m: return None
    h,mi,sec=m.groups(); return int(h or 0)*3600+int(mi or 0)*60+float(sec or 0)
out=[]
for v in r3["items"]:
    pub=datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z","+00:00"))
    if pub < cutoff: continue
    desc=v["snippet"].get("description","")
    out.append({"video_id":v["id"],"title":v["snippet"]["title"],"published_at":v["snippet"]["publishedAt"],
      "description":desc,"description_len":len(desc),"tags":v["snippet"].get("tags",[]),
      "privacy":v.get("status",{}).get("privacyStatus"),"duration_sec":dur(v.get("contentDetails",{}).get("duration")),
      "views":int(v["statistics"].get("viewCount",0) or 0),"likes":int(v["statistics"].get("likeCount",0) or 0),
      "comments":int(v["statistics"].get("commentCount",0) or 0),"url":f"https://www.youtube.com/watch?v={v['id']}"})
out.sort(key=lambda x:x["published_at"],reverse=True)
data={"checked_at":now.isoformat(),"window_start":cutoff.isoformat(),"count_48h":len(out),"channel":channel_stats(),"videos":out}
open("/home/hatch/data/perpetua/deep_dive_pull_48h_2026-12-16.json","w").write(json.dumps(data,ensure_ascii=False,indent=1))
print(json.dumps(data,ensure_ascii=False,indent=1))
