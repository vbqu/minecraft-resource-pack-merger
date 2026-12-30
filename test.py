"""Browser integration tests for PackWeave by vbqu."""
import io
import json
import os
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from playwright.sync_api import sync_playwright


def archive(name, files):
    data = io.BytesIO()
    with ZipFile(data, "w", ZIP_DEFLATED) as z:
        for path, content in files.items():
            z.writestr(path, content)
    return dict(name=name + ".zip", mimeType="application/zip", buffer=data.getvalue())


def export(page):
    with page.expect_download(timeout=5000) as save:
        page.click("#save")
    with ZipFile(save.value.path()) as z:
        assert z.testzip() is None
        return {key: z.read(key) for key in z.namelist()}


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    page = browser.new_page(viewport={"width": 1160, "height": 860}, offline=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.set_default_timeout(3000)
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    page.click("#demo")
    assert not errors, errors
    page.locator("button", has_text="Combine").first.click()
    page.locator("button", has_text="Combine").last.click()
    page.locator("#list .row").last.get_by_text("A", exact=True).click()
    page.mouse.move(0, 0)
    if os.getenv("SCREENSHOT"):
        page.screenshot(path="preview.png", full_page=True)
    result = export(page)
    assert len(result) == 5
    assert json.loads(result["pack.mcmeta"])["pack"]["description"] == "Willow"
    assert set(json.loads(result["assets/weave/sounds.json"])) == {"willow", "dusk"}
    assert json.loads(result["assets/weave/lang/en_us.json"]) == {
        "title": "Dusk", "willow": "Willow", "dusk": "Dusk"
    }
    page.set_viewport_size({"width": 360, "height": 740})
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.click("#clear")
    assert page.is_disabled("#save")
    a, b = page.locator('input[type=file]').all()
    for bad in [{"../bad": "x"}, {"foo": "x"}, {"pack.mcmeta": "invalid"}]:
        a.set_input_files(archive("broken", bad))
        page.wait_for_selector("#status:not(:empty)")
        assert page.is_disabled("#save")
    common = {"pack.mcmeta": b'{"pack":{"pack_format":18,"description":"x"}}'}
    a.set_input_files(archive("left", {**common, "a": b"x", "both": b"\x00"}))
    b.set_input_files(archive("right", {**common, "b": b"y", "both": b"\xff"}))
    page.wait_for_selector("#save:enabled")
    assert page.locator("#list .row").count() == 1
    assert export(page) == {**common, "a": b"x", "b": b"y", "both": b"\xff"}
    page.fill("#search", "missing")
    assert not page.locator("#list .row").count()
    page.click("#allA")
    assert export(page)["both"] == b"\x00"
    assert not errors, errors
    print("All checks passed.")
    browser.close()
