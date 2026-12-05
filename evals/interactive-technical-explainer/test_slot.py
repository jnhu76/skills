from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 360, "height": 640})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    page.set_content(Path(__file__).with_name("slot.html").read_text())
    assert page.evaluate("""() => {
      const s = initial(), original = JSON.stringify(s);
      const event = Object.freeze({kind: 'write', generation: 1});
      Object.freeze(s.pending); Object.freeze(s);
      const a = step(s, event), b = step(s, event);
      return JSON.stringify(s) === original && JSON.stringify(a) === JSON.stringify(b)
        && JSON.stringify(snapshot(a)) === JSON.stringify({generation: 1, blockers: ['release'], eligible: false})
        && step(s, {kind: 'reuse', generation: 1}) === s;
    }""")
    for first, second, blocked in [("write", "release", "release"), ("release", "write", "write")]:
        page.click("#reset")
        assert page.locator("#result").inner_text() == "Blocked: write, release"
        assert page.locator("#reuse").is_disabled()
        page.click("#" + first)
        assert page.locator("#result").inner_text() == "Blocked: " + blocked
        assert page.locator("#reuse").is_disabled()
        page.click("#" + second)
        assert page.locator("#result").inner_text() == "Eligible"
        page.click("#reuse")
        assert page.locator("#identity").inner_text() == "Generation 2"
        assert page.locator("#result").inner_text() == "Blocked: write, release"
        page.click("#stale")
        assert page.locator("#result").inner_text() == "Blocked: write, release"
        assert page.locator("#identity").inner_text() == "Generation 2"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors, errors
    print("PASS: direct deterministic immutable transition, two legal orders, reuse, stale completion, narrow viewport overflow and browser errors")
    print("Chromium:", browser.version)
    browser.close()
