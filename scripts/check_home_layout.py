"""Check the rendered bilingual names on a running preview or public site.

Requires Playwright and a Chromium browser. Pass --channel msedge for Edge.
"""
import argparse

from playwright.sync_api import sync_playwright


def check_names(page, base_url, width, language):
    page.set_viewport_size({"width": width, "height": 840})
    path = "/zh/" if language == "zh" else "/"
    response = page.goto(base_url + path, wait_until="networkidle")
    assert response and response.ok, (width, path)
    page.evaluate("document.fonts.ready")
    # A block's own bounding box stays rectangular when its text wraps.
    # Measure text ranges to catch a split Chinese character or English surname.
    rectangles = page.locator("#identity-title span").evaluate_all(
        """els => els.map(el => {
            const range = new Range();
            range.selectNodeContents(el);
            return [...range.getClientRects()].map(r => [r.left, r.right, r.top, r.bottom]);
        })"""
    )
    assert len(rectangles) == 2, (width, path)
    for lines in rectangles:
        assert len(lines) == 1 and 0 <= lines[0][0] < lines[0][1] <= width, (width, path, lines)
    assert rectangles[0][0][3] < rectangles[1][0][2], (width, path, rectangles)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_url", help="Origin of the built site")
    parser.add_argument("--channel", help="Optional Chromium browser channel")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        page = browser.new_page(reduced_motion="reduce")
        for width in (320, 390, 680, 681, 1024, 1280, 1440):
            for language in ("en", "zh"):
                check_names(page, args.base_url.rstrip("/"), width, language)
        browser.close()
    print("PASS: both names are complete and on distinct lines in all 14 layouts.")


if __name__ == "__main__":
    main()
