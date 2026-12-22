"""Run with python tests/browser-smoke.py /absolute/path/to/Skillvoryn or a standalone .html file.
Requires Playwright with Chromium installed. Optional CHROMIUM points to an alternative binary.
"""
from playwright.sync_api import sync_playwright
import os,sys,pathlib,subprocess,tempfile,zipfile,json
binary=pathlib.Path(sys.argv[1]).resolve()
server=None
if binary.suffix==".html":
    url=binary.as_uri()
else:
    server=subprocess.Popen([str(binary)],stdout=subprocess.PIPE,text=True,env=dict(os.environ,SKILLVORYN_HEADLESS="1"))
    server.stdout.readline()
    url=server.stdout.readline().strip()
try:
    with sync_playwright() as p, tempfile.TemporaryDirectory() as td:
        br=p.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        t=br.new_page()
        t.on("dialog",lambda d:d.accept())
        t.goto(url)
        t.click("#demo")
        assert t.locator("#count").inner_text()=="2"
        assert "Version conflict" in t.inner_text("#list")
        with t.expect_download() as event:
            t.click("#export")
        dest=pathlib.Path(td)/"sample.zip"
        event.value.save_as(dest)
        with zipfile.ZipFile(dest) as archive:
            assert archive.testzip() is None
            manifest=json.loads(archive.read("document-review/manifest.json"))
            assert len(manifest)==2 and all(x["conflict"] for x in manifest)
        br.close()
finally:
    if server:
        server.terminate()
        server.wait()
