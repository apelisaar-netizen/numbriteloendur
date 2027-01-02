"""Käivita CHROMIUM_PATH=/usr/bin/chromium python tests/keel.py."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1] / "eesti-keel"
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page(offline=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://nutilend.test/**", lambda route: route.fulfill(
        path=root / route.request.url.split("/",3)[-1]))
    page.goto("https://nutilend.test/index.html")
    page.set_default_timeout(3000)
    find = page.locator
    expect(find(".tile")).to_have_count(14)
    # Juhuarvu fikseerimisel jäävad loendid algsesse järjekorda.
    page.evaluate("Math.random=()=>0.999999")
    for width, height in [(320,568),(568,320),(1280,720)]:
        page.set_viewport_size(dict(width=width,height=height))
        for i in range(14):
            find(".tile").nth(i).click()
            find("#example").press("Enter")
            expect(find("#demo")).to_be_visible()
            page.keyboard.press("Escape")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (i,width)
            if i in [4,5,7,10]:
                find("#answers button").first.click()
                find("#undo").click()
                for btn in reversed(find("#answers button").all()):
                    btn.click()
            elif i==8:
                find("#answers button").nth(1).click()
            elif i==11:
                for index in [3,2]:
                    find("#answers button").nth(index).click()
            elif i==13:
                for index in range(72, 81):
                    find("#answers button").nth(index).click()
            else:
                find("#answers button").first.click()
            expect(find("#feedback")).to_contain_text("✓")
            find("#next").press("Enter")
            expect(find("#progress")).to_contain_text("2 /")
            find("#leave").click()
    find("#prefs").click()
    find("[name=type]").select_option("write")
    find("[name=theme]").select_option("Loomad")
    find("[name=amount]").select_option("3")
    find("#options .primary").click()
    page.reload()
    page.evaluate("Math.random=()=>0.999999")
    find(".tile").nth(4).click()
    for word in ["kana","lammas","koer"]:
        entry=find("#answers input")
        if word=="kana":
            entry.fill("kala")
            entry.press("Enter")
            expect(find("#feedback")).to_contain_text("✗")
        entry.fill(word.upper())
        entry.press("Enter")
        find("#next").click()
    expect(find("#feedback")).to_contain_text("2 / 3")
    assert not errors, errors
    print("14 mängu, kolm ekraanisuurust, näited, tagasivõtmine, seadete säilimine ja vooru kokkuvõte korras.")
    browser.close()
