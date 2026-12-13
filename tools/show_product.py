import json
import sys

data = json.load(open(sys.argv[1]))
for key in ["nameShort", "nameLong", "version", "commit", "quality", "extensionsGallery"]:
    print(key, "=", json.dumps(data.get(key), ensure_ascii=False)[:1500])
