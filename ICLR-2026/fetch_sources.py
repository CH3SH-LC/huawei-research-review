"""按需取回没有随库保存的上游代码，按字节校验，不执行下载内容。
Fetch the referenced source files that are not bundled. Never execute them.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from urllib.parse import quote
import time

BASE = Path(__file__).resolve().parent
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination",type=Path,help="输出目录 / Destination directory")
    parser.add_argument("--ref",type=int,choices=[250,358],help="仅取一篇 / Restrict to one review")
    args = parser.parse_args()
    index = json.loads((BASE / "upstream" / "files.json").read_text("utf8"))
    allowed = {"xywen97/ReasoningScaffolding", "NESA-Lab/Contextual-and-Seasonal-LSTMs-for-TSAD"}
    for x in index:
        if x['archived'] or (args.ref is not None and x['n']!=args.ref):
            continue
        part = PurePosixPath(x['path'])
        if x['project'] not in allowed or '..' in part.parts or part.is_absolute():
            raise ValueError(x['path'])
        out = args.destination / str(x['n']) / part
        if out.exists():
            if hashlib.sha256(out.read_bytes()).hexdigest()!=x["sha256"]:
                raise FileExistsError(f"已存在且内容不同 / Existing file differs: {out}")
            print("OK", out)
            continue
        path = quote(x['path'],safe="/")
        url = f"https://raw.githubusercontent.com/{x['project']}/{x['commit']}/{path}"
        for k in range(3):
            try:
                with urlopen(Request(url,headers={"User-Agent":"paper-review-source-check"}),timeout=30) as reply:
                    data = reply.read(x["bytes"]+1)
                break
            except OSError:
                if k == 2:
                    raise
                time.sleep(1+k)
        if len(data)!=x["bytes"] or hashlib.sha256(data).hexdigest()!=x["sha256"]:
            raise ValueError(f"下载内容与记录不符 / Digest mismatch: {url}")
        out.parent.mkdir(parents=True,exist_ok=True)
        with out.open("xb") as f:
            f.write(data)
        print("OK", out)
if __name__=="__main__":
    main()
