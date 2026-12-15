"""Responsive layout + real pairing screen, with synthetic data and no external network."""
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import threading
import json
import mimetypes
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web-preview"
OUT.mkdir(exist_ok=True)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/hello":
            data = json.dumps({"id":"test-device","pairing":True,"pairPin":True,"pin":False,"owner":False,"mode":"basic"}).encode()
            typ = "application/json"
        else:
            file = ROOT / "ui" / ("index.html" if path == "/" else "assets/" + path.removeprefix("/ui/"))
            if not file.is_file() or not file.resolve().is_relative_to(ROOT / "ui"):
                self.send_error(404)
                return
            data = file.read_bytes()
            typ = mimetypes.guess_type(file.name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", typ)
        self.end_headers()
        self.wfile.write(data)
    def log_message(self, *args):
        pass
server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}"
# Layout-only fixture. Uses production styles and class names; no API, actions or real child data.
fixture = """<div class="shell"><nav class="side" aria-label="KidGuard"><div class="brand"><span class="badge">KG</span>KidGuard</div><div class="slab">Thiết bị</div><button class="kidn on">Điện thoại thử nghiệm</button><div class="slab">Quản lý</div><button class="nav on">Trang chủ</button><button class="nav">Ứng dụng</button><button class="nav">Quy tắc</button><button class="nav">Báo cáo</button><button class="nav">Cài đặt</button></nav><div class="mainc"><div class="wrap"><div class="head"><span class="av" style="background:#087e77">T</span><div><div class="t1">Điện thoại thử nghiệm</div><div class="st"><i class="dot on"></i>Dữ liệu minh họa</div></div></div><button class="qsbar">Tìm chức năng</button><div class="kg-pagehead"><span class="badge">⌂</span><h1>Trang chủ</h1></div><div id="body"><div class="g2 w"><div><section class="hero"><div class="lab">Thời gian còn lại</div><div class="big">1 giờ 20 phút</div><div class="meta">Đã dùng 40 phút / 2 giờ</div><div class="bar"><i style="width:33%"></i></div><button class="pri hb">Thiết lập giới hạn</button></section></div><div><section class="list"><div class="lhead"><h2>Ứng dụng hôm nay</h2></div><div class="li"><span class="ib">A</span><span class="x"><b>Ứng dụng học tập</b><span class="sub">25 phút</span></span></div><div class="li"><span class="ib">B</span><span class="x"><b>Ứng dụng giải trí</b><span class="sub">15 phút</span></span></div></section><div class="card"><h2>Lịch sử dụng</h2><p>Giờ học · 08:00–16:00</p><p>Giờ ngủ · 21:00</p></div></div></div></div></div></div><nav class="bnav" aria-label="Điều hướng"><button class="on"><b>⌂</b><span>Trang chủ</span></button><button><b>▦</b><span>Ứng dụng</span></button><button><b>◷</b><span>Quy tắc</span></button><button><b>◉</b><span>Vị trí</span></button><button><b>…</b><span>Thêm</span></button></nav></div>"""
def check_width(page, label):
    sizes = page.evaluate("({w:document.documentElement.clientWidth,s:document.documentElement.scrollWidth,b:document.body.scrollWidth})")
    assert max(sizes["s"],sizes["b"]) <= sizes["w"] + 1, (label, sizes)
with sync_playwright() as p:
    for engine in ("chromium","webkit"):
        browser = getattr(p, engine).launch()
        for width,height in [(320,700),(390,844),(768,1024),(1024,768),(1440,900)]:
            page = browser.new_page(viewport={"width":width,"height":height},locale="en-US",color_scheme="light")
            page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(url+"/") and route.request.method=="GET" else route.abort())
            page.goto(url,wait_until="domcontentloaded")
            page.locator("#code").wait_for()
            assert page.locator("#go").is_visible()
            assert page.evaluate("lang") == "vi"
            check_width(page, f"{engine} pair {width}")
            page.screenshot(path=OUT/f"{engine}-{width}-pair.png",full_page=True)
            page.evaluate("(markup) => { const a=document.querySelector('#app');a.className='';a.innerHTML=markup; }",fixture)
            assert page.locator(".side").is_visible() == (width>=960)
            assert page.locator(".bnav").is_visible() == (width<960)
            check_width(page, f"{engine} fixture {width}")
            page.screenshot(path=OUT/f"{engine}-{width}-layout-fixture.png",full_page=True)
            page.evaluate("document.documentElement.setAttribute('data-theme','dark')")
            check_width(page, f"{engine} dark {width}")
            if width in (390,1440):
                page.screenshot(path=OUT/f"{engine}-{width}-dark-fixture.png",full_page=True)
            page.close()
            print("PASS",engine,width,flush=True)
        browser.close()
server.shutdown()

# Exercise the actual upstream rendering path on a synthetic local device.
# No real tokens, external connections, or mutating requests are used.
import subprocess
import urllib.request
import time
mock = subprocess.Popen(["node", str(ROOT / "scripts/shots/server.mjs"), "--lang", "vi", "--kids", "bin:8771"], cwd=ROOT)
local = "http://127.0.0.1:8771"
try:
    for _ in range(50):
        try:
            with urllib.request.urlopen(local+"/api/hello", timeout=1) as response:
                hello = json.load(response)
            break
        except Exception:
            time.sleep(.2)
    else:
        raise RuntimeError("Sample phone did not start")
    kid = {"id":hello["id"],"token":"a"*48,"name":"Thiết bị mẫu","via":"lan","target":local,"lv":1}
    with sync_playwright() as p:
        for engine in ("chromium","webkit"):
            browser = getattr(p,engine).launch()
            for width,height in [(390,844),(768,1024),(1024,768),(1440,900)]:
                page = browser.new_page(viewport={"width":width,"height":height},locale="vi-VN",color_scheme="light")
                page.route("**/*",lambda route:route.continue_() if route.request.url.startswith(local+"/") and route.request.method in ("GET","OPTIONS") else route.abort())
                page.add_init_script("localStorage.setItem('kg.kids',"+json.dumps(json.dumps([kid]))+");localStorage.setItem('kg.lang','vi');")
                page.goto(local,wait_until="domcontentloaded")
                page.locator(".hero").wait_for(timeout=20000)
                for name,section,ready in [("home",None,".hero"),("apps","a-apps","#f-q"),("rules",None,"#monCard"),("set","s-sec","[data-sec='s-sec'].sg-cur")]:
                    page.evaluate("(name) => goTab(name)",name)
                    if section:
                        page.evaluate("(section) => subOpen(section)",section)
                    page.locator(ready).first.wait_for(state="visible",timeout=10000)
                    check_width(page,f"{engine} actual {name} {width}")
                    page.screenshot(path=OUT/f"{engine}-{width}-{name}-sample.png",full_page=True)
                print("PASS actual tabs",engine,width,flush=True)
                page.close()
            browser.close()
finally:
    mock.terminate()
    mock.wait(timeout=10)

