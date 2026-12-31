"""Browser regression. Run against a prepared localhost release or the deployed URL."""
from playwright.sync_api import sync_playwright
import sys

url = sys.argv[1].rstrip("/")
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome", headless=True)
    page = b.new_page(viewport={"width": 390, "height": 850})
    requests = []
    page.on("request", lambda r: requests.append(r.post_data_json) if r.url.endswith("/api/predict") else None)
    assert page.goto(url, timeout=60000).status == 200
    result = page.locator('#result')
    run_button = page.locator('#run')
    run_button.click()
    assert "Draw" in result.inner_text() and not requests
    box = page.locator("#pad").bounding_box()
    for x in (0.5, 0.01):
        page.mouse.move(box["x"] + x * box["width"], box["y"] + 10)
        page.mouse.down()
        page.mouse.move(box["x"] + x * box["width"], box["y"] + box["height"] - 10, steps=8)
        page.mouse.up()
        run_button.click()
        page.wait_for_function("document.querySelector('#result').textContent.includes('Prediction')")
        features = requests[-1]["features"]
        assert len(features) == 64 and 0 < max(features) <= 1 and min(features) >= 0
        if x < 0.1:
            assert all(value == 0 or index % 8 == 0 for index, value in enumerate(features))
        page.locator('#clear').click()
        assert not result.inner_text()
    page.wait_for_timeout(200)
    assert not result.inner_text()
    b.close()
