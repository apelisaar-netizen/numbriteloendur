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
    assert page.evaluate("[...opposites,...similar].every(row=>usage[row[1]]?.length===4)")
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
            if i in [4,5,6,7,10]:
                find("#answers button").first.click()
                find("#undo").click()
                buttons = list(reversed(find("#answers button").all()))
                extras = {4:1,5:2,6:2}.get(i,0)
                if extras:
                    assert len(buttons) >= 4
                    buttons[-1].click()
                    for btn in buttons[1:-extras]:
                        btn.click()
                    expect(find("#feedback")).to_contain_text("✗")
                    for _ in buttons[:-extras]:
                        find("#undo").click()
                for btn in (buttons[:-extras] if extras else buttons):
                    btn.click()
            elif i==8:
                find("#answers button").nth(1).click()
                expect(find("#next")).to_be_hidden()
                find("#answers button").first.click()
            elif i in [0,1,9]:
                for _ in range(2):
                    expect(find("#next")).to_be_hidden()
                    find("#answers button").first.click()
            elif i==11:
                for index in [3,2,1]:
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
    find("#leave").click()
    find("#prefs").click()
    find("[name=level]").select_option("3")
    find("[name=type]").select_option("pick")
    find("#options .primary").click()
    find(".tile").nth(7).click()
    for btn in reversed(find("#answers button").all()):
        btn.click()
    expect(find("#feedback")).to_contain_text("Pardid ei uju")
    find("#leave").click()
    find(".tile").nth(9).click()
    for _ in range(3):
        expect(find("#next")).to_be_hidden()
        find("#answers button").first.click()
    expect(find("#next")).to_be_visible()
    find("#leave").click()
    find("#prefs").click()
    find("[name=level]").select_option("1")
    find("#options .primary").click()
    find(".tile").first.click()
    expect(find("#answers button")).to_have_count(2)
    find("#answers button").first.click()
    expect(find("#next")).to_be_visible()
    assert not errors, errors
    print("14 mängu, kolm ekraanisuurust, näited, tagasivõtmine, seadete säilimine ja vooru kokkuvõte korras.")
    browser.close()
