"""Numbrilennu kasutusteekonnad ilma võrguühenduseta."""
import os
import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

HTML = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")


class Numbrilend(unittest.TestCase):
    def setUp(self):
        pw = self.enterContext(sync_playwright())
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        self.addCleanup(browser.close)
        self.page = browser.new_page(offline=True)
        self.page.set_default_timeout(5000)
        self.errors = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.set_content(HTML)
        self.find = self.page.locator
        expect(self.find("#num")).to_have_text("1")

    def tearDown(self):
        self.assertEqual(self.errors, [])

    def choose(self, n):
        self.find("#jump").click()
        self.find("#start").fill(str(n))
        self.find("#start").press("Enter")
        expect(self.find("#box")).not_to_be_visible()

    def test_loendamine(self):
        expect(self.find("#minus")).to_be_disabled()
        self.choose(9)
        expect(self.find("#board i.on")).to_have_count(9)
        self.find("#plus").click()
        expect(self.find("#num")).to_have_text("10")
        expect(self.find("#word")).to_have_text("kümme")
        expect(self.find("#board i.on")).to_have_count(1)
        self.find("#minus").click()
        expect(self.find("#num")).to_have_text("9")
        self.choose(999)
        self.find("#plus").click()
        expect(self.find("#num")).to_have_text("1 000")
        expect(self.find("#plus")).to_be_disabled()
        self.find("#reset").click()
        expect(self.find("#num")).to_have_text("1")

    def test_automaatne_loendamine(self):
        self.page.clock.install()
        self.find("#go").click()
        self.page.clock.run_for(1100)
        expect(self.find("#num")).to_have_text("2")
        self.find("#go").click()
        self.page.clock.run_for(1500)
        expect(self.find("#num")).to_have_text("2")

    def test_ekraanid(self):
        sizes = [(320, 568), (360, 640), (390, 844), (412, 915),
                 (568, 320), (667, 375), (844, 390), (768, 1024),
                 (1024, 600), (1280, 720), (1366, 768), (1920, 1080)]

        def check_fit(mode):
            for width, height in sizes:
                with self.subTest(mode=mode, width=width, height=height):
                    self.page.set_viewport_size(dict(width=width, height=height))
                    self.assertEqual(self.page.evaluate("""
                        () => [document.documentElement.scrollWidth - innerWidth,
                               document.documentElement.scrollHeight - innerHeight]
                    """), [0, 0])
                    expect(self.find("#board")).to_be_in_viewport(ratio=1)
                    expect(self.find("#plus")).to_be_in_viewport(ratio=1)

        self.choose(777)
        check_fit("loendur")
        self.find("#challengeToggle").click()
        check_fit("ennustus")
        self.page.set_viewport_size(dict(width=320, height=568))
        self.find("#keys button").first.click()
        self.find("#keys button").last.click()
        expect(self.find("#guess")).to_have_value("")
        self.find("#keys button").first.click()
        self.find("#plus").click()
        expect(self.find("#feedback")).to_contain_text("ÕIGE ARV ON")
        check_fit("tagasiside")

    def test_ennustus(self):
        self.find("#challengeToggle").click()
        guess = self.find("#guess")
        plus = self.find("#plus")
        for value in ("", "0", "51", "1.5"):
            guess.fill(value)
            expect(plus).to_be_disabled()
        start = int(self.find("#num").text_content())
        self.assertTrue(1 <= start <= 45)
        for step in range(1, 6):
            answer = start + step
            guess.fill("1" if step == 1 else str(answer))
            plus.click()
            expect(self.find("#num")).to_have_text(str(answer))
            prefix = "ÕIGE ARV ON " if step == 1 else "ÕIGE! VASTUS ON "
            expect(self.find("#feedback")).to_contain_text(f"{prefix}{answer}.")
            expect(plus).to_be_disabled()
        expect(self.find("#challengeProgress")).to_have_text("VIIS SAMMU TEHTUD.")
        self.find("#newChallenge").click()
        expect(guess).to_be_editable()
        self.find("#challengeToggle").click()
        expect(self.find("#challenge")).to_be_hidden()
        expect(self.find("#go")).to_be_enabled()


if __name__ == "__main__":
    unittest.main(verbosity=2)
