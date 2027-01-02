"""Numbrilennu kasutusteekonnad ilma võrguühenduseta."""
import os
import re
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
        self.find("#game0").click()
        expect(self.find("#num")).to_have_text("1")

    def tearDown(self):
        self.assertEqual(self.errors, [])

    def switch_game(self, index):
        self.find("#switchGame").click()
        self.find("#choices button").nth(index).click()

    def test_keelelink(self):
        self.find("#back").click()
        self.page.set_viewport_size({"width": 320, "height": 568})
        link = self.page.get_by_role("link", name="EESTI KEELE MÄNGUD")
        expect(link).to_be_in_viewport(ratio=1)
        self.assertTrue((Path(__file__).resolve().parents[1] / link.get_attribute("href")).is_file())

    def test_naited(self):
        self.page.set_viewport_size({"width": 320, "height": 568})
        for i in range(14):
            if i:
                self.switch_game(i)
            if i == 1:
                self.find('#predictionRange [value="10"]').click()
            if i in (2, 3):
                self.find("#limits button[type=submit]").click()
            expect(self.find("#sample")).to_be_in_viewport(ratio=1)
            self.find("#sample").click()
            expect(self.find("#lesson")).to_be_visible()
            self.find("#nextStep").click()
            expect(self.find("#lessonMath")).not_to_be_empty()
            self.find("#prevStep").click()
            self.find("#tryIt").click()
            expect(self.find("#lesson")).not_to_be_visible()

    def test_ule_kumne(self):
        for i in (2, 3):
            self.switch_game(i)
            self.find("#limit").fill("13")
            self.find("#crossTen").check()
            self.page.evaluate("Math.random=()=>0.99")
            self.find("#limits button[type=submit]").click()
            self.find("#sample").click()
            expect(self.find("#lessonMath")).to_have_text("8 + 5 = ?" if i == 2 else "13 − 5 = ?")
            self.find("#tryIt").click()
            for attempt in range(3):
                self.find("#guess").fill("0")
                self.find("#checkAnswer").click()
                expect(self.find("#sample")).to_have_text("NÄIDE" if attempt < 2 else "LAHENDUS")
            self.find("#sample").click()
            for _ in range(2):
                self.find("#nextStep").click()
            expect(self.find("#lessonMath")).to_have_text("4 + 6 = 10" if i == 2 else "13 − 3 = 10")
            expect(self.find("#lessonDots .moving")).to_have_count(6 if i == 2 else 3)
            self.find("#nextStep").click()
            expect(self.find("#lessonMath")).to_have_text("10 + 3 = 13" if i == 2 else "10 − 6 = 4")
            self.find("#tryIt").click()

    def test_opetaja_piir(self):
        self.find("#back").click()
        self.find("#game14").click()
        self.find('[name=cap]').select_option("10")
        self.find("#preferences .primary").click()
        self.find("#game4").click()
        expect(self.find('#variant option').nth(3)).to_be_disabled()
        self.switch_game(6)
        expect(self.find('#variant option[value="KUNI 20"]')).to_be_disabled()
        self.find("#variant").select_option("SUMMA ON 10")
        for _ in range(2):
            expect(self.find("#sample")).to_be_enabled()
            text = self.find("#task").text_content()
            self.assertTrue(text.endswith("= 10"))
            known = int(re.search(r"\d+", text).group())
            self.find("#answers").get_by_text(str(10-known), exact=True).click()
        self.page.evaluate("Math.random=()=>0.99999")
        self.switch_game(11)
        self.assertEqual(sorted(map(int,self.find("#answers button").all_text_contents())), [7,8,9,10])
        self.switch_game(2)
        expect(self.find("#limit")).to_have_attribute("max","10")
        expect(self.find("#crossTen")).to_be_disabled()

    def test_sajaliste_vihje(self):
        self.find("#back").click()
        self.find("#game14").click()
        self.find('[name=cap]').select_option("100")
        self.find('[name=difficulty]').select_option("2")
        self.find("#preferences .primary").click()
        self.page.evaluate("() => {let values=[.999,.9,.985]; Math.random=()=>values.shift()??.5}")
        self.find("#game5").click()
        expect(self.find("#task")).to_have_text("100□99")
        for _ in range(2):
            self.find("#answers button").first.click()
        expect(self.find("#result")).to_contain_text("SAJALISI: 1 JA 0")

    def test_pais(self):
        icons = self.find("#tiles b").all_text_contents()[:14]
        self.assertEqual(self.find("#choices button").evaluate_all("items => items.map(b => b.dataset.icon)"), icons)
        expect(self.find("#switchGame")).to_have_attribute("data-icon", icons[0])
        for i in range(4, 14):
            self.switch_game(i)
            expect(self.find("#switchGame")).to_have_attribute("data-icon", icons[i])
            expect(self.find("#switchGame")).to_have_text(self.find(f"#game{i}").evaluate("el => el.lastChild.textContent"))
        self.switch_game(0)
        self.find("#switchGame").press("Enter")
        self.page.keyboard.press("Escape")
        expect(self.find("#switchGame")).to_be_focused()
        self.find("#back").press("Enter")
        expect(self.find("#game0")).to_be_focused()

    def choose(self, n):
        field = self.find("#directNumber")
        field.fill(str(n))
        field.press("Enter")

    def test_jargutabel(self):
        self.find("#diskToggle").click()
        self.choose(999)
        self.page.get_by_role("button", name="LISA 1", exact=True).press("Enter")
        expect(self.find("#num")).to_have_text("1 000")
        expect(self.find("#board article:first-child i.on")).to_have_count(1)
        self.find("#minus").click()
        expect(self.find("#num")).to_have_text("999")
        expect(self.find("#board i.on")).to_have_count(27)
        self.find("#maskAnswer").click()
        expect(self.find("#num")).to_be_hidden()
        self.find("#maskAnswer").click()
        self.choose(125)
        self.find("#board article:nth-child(2) i.on").drag_to(
            self.find("#board article:nth-child(3)"))
        expect(self.find(".exchangeDemo i.on")).to_have_count(10)
        self.page.get_by_role("button", name="LAHUTA 10", exact=True).click()
        expect(self.find("#hint")).to_have_text("100 + 10 + 5 = 115")
        self.find("#rangeChoice").select_option("99")
        expect(self.find("#board article:visible")).to_have_count(2)
        expect(self.find("#plus")).to_be_disabled()
        self.find("#rangeChoice").select_option("auto")
        self.choose(99)
        self.find("#go").click()
        expect(self.find("#num")).to_have_text("100")
        self.find("#go").click()
        self.choose(489)
        for width, height in ((320, 568), (568, 320), (1280, 720)):
            self.page.set_viewport_size(dict(width=width, height=height))
            expect(self.find("#plus")).to_be_in_viewport(ratio=1)
            self.assertTrue(self.page.evaluate(
                "document.documentElement.scrollWidth <= innerWidth && document.documentElement.scrollHeight <= innerHeight"))
        self.find("#diskToggle").click()
        expect(self.find("#board article:visible")).to_have_count(3)

    def test_suurtahed(self):
        def check_text():
            visible = self.page.locator("body").inner_text()
            self.assertEqual(visible, visible.upper())

        self.page.set_viewport_size(dict(width=320, height=568))
        self.assertEqual(self.page.title(), "NUMBRILEND")
        check_text()
        expect(self.page.get_by_role("button", name="VALI ARV")).to_have_count(0)
        self.find("#go").click()
        check_text()
        self.start_prediction()
        check_text()
        self.find("#finishExercise").click()
        self.switch_game(2)
        self.find("#limits button[type=submit]").click()
        self.find("#guess").fill("0")
        self.find("#checkAnswer").click()
        check_text()
        self.find("#finishExercise").click()
        check_text()

    def test_jarkude_summa(self):
        hint = self.find("#hint")
        for value, expected in [(7, "7"), (14, "10 + 4 = 14"),
                                (103, "100 + 3 = 103"), (1000, "1 000"),
                                (125, "100 + 20 + 5 = 125")]:
            self.choose(value)
            expect(hint).to_have_text(expected)
        colors = "(els) => els.map(el => getComputedStyle(el).color)"
        self.assertEqual(self.find("#hint span").evaluate_all(colors),
                         self.find("#board article").evaluate_all(colors)[1:])
        self.find("#plus").click()
        expect(hint).to_have_text("100 + 20 + 6 = 126")

    def test_arvujargud_pallimudelina(self):
        self.choose(753)
        expect(self.find("#board .place-2 .place-value")).to_have_text("7 × 100 = 700")
        expect(self.find("#board .place-2 .hundred-dot")).to_have_count(700)
        expect(self.find("#board .place-1 .place-value")).to_have_text("5 × 10 = 50")
        expect(self.find("#board .place-1 .ten-bead")).to_have_count(50)
        expect(self.find("#board .place-0 .place-value")).to_have_text("3 × 1 = 3")
        expect(self.find("#board .place-0 .dots > i.on")).to_have_count(3)
        self.choose(1000)
        expect(self.find("#board .place-3 .place-value")).to_have_text("1 × 1 000 = 1 000")
        expect(self.find("#board .place-3 .hundred-layer")).to_have_count(10)

    def test_vordle_arve_nimetus(self):
        self.find("#back").click()
        expect(self.find("#game5")).to_contain_text("VÕRDLE ARVE")
        self.find("#game5").click()
        expect(self.find("#instruction")).to_have_text("VALI ÕIGE MÄRK: <, = VÕI >.")

    def test_automaatsed_jargud(self):
        names = ["tuhandelised", "sajalised", "kümnelised", "ühelised"]
        visible = self.find("#board article:visible")
        expect(self.find("#rangeChoice")).to_have_value("auto")
        def verify(count):
            expect(visible).to_have_count(count)
            self.assertEqual(visible.evaluate_all("(els) => els.map(el => el.firstChild.data)"),
                             names[-count:])
        verify(1)
        for count, last in enumerate((9, 99, 999), 1):
            self.choose(last)
            verify(count)
            self.find("#plus").click()
            verify(count + 1)
            self.find("#minus").click()
            verify(count)
        self.find("#directNumber").fill("1000")
        verify(4)
        self.find("#directNumber").fill("5")
        verify(1)

    def test_vahemikud_ja_vihje(self):
        for count, maximum in enumerate((9, 99, 999, 9999), 1):
            self.find("#rangeChoice").select_option(str(maximum))
            expect(self.find("#board article:visible")).to_have_count(count)
            self.choose(maximum)
            expect(self.find("#plus")).to_be_disabled()
        self.find("#rangeChoice").select_option("9")
        expect(self.find("#num")).to_have_text("9")
        self.start_prediction()
        self.find("#clue").click()
        expect(self.find("#challengeText")).to_contain_text("+ 1")
        self.switch_game(2)
        self.find("#limits button[type=submit]").click()
        self.find("#clue").click()
        expect(self.find("#challengeText")).to_contain_text("LEIA SUMMA.")
        self.switch_game(0)
        expect(self.find("#num")).to_have_text("9")
        expect(self.find("#board article:visible")).to_have_count(1)

    def test_otsesisestus(self):
        field = self.find("#directNumber")
        self.page.keyboard.type("125")
        expect(self.find("#hint")).to_have_text("100 + 20 + 5 = 125")
        expect(self.find("#board i.on")).to_have_count(8)
        field.press("Enter")
        self.find("#go").click()
        self.find("#num").click(force=True)
        self.page.keyboard.type("14")
        expect(self.find("#word")).to_have_text("neliteist")
        expect(self.find("#go")).to_contain_text("Alusta")
        field.press("Escape")
        expect(self.find("#num")).to_have_text("125")
        self.find("#rangeChoice").select_option("9")
        field.fill("12")
        expect(field).to_have_attribute("aria-invalid", "true")
        field.blur()
        expect(self.find("#num")).to_have_text("9")
        field.fill("6")
        field.press("Enter")
        expect(self.find("#num")).to_have_text("6")
        self.start_prediction()
        expect(field).to_be_hidden()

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
        expect(self.find("#plus")).to_be_enabled()
        self.choose(9998)
        self.find("#plus").click()
        expect(self.find("#num")).to_have_text("9 999")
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

    def test_puuduv_arv_liitmistehtes(self):
        self.find("#back").click()
        self.page.evaluate("Math.random = () => 0")
        self.find("#game6").click()
        for i in range(3):
            expect(self.find("#answers")).not_to_have_attribute("inert", "")
            task = self.find("#task")
            slot = task.locator(".answer-slot")
            expect(slot).to_have_attribute("aria-label", "SUMMA KOHT" if i == 1 else "PUUDUVA LIIDETAVA KOHT")
            terms = task.text_content().replace("+", " ").replace("=", " ").split()
            self.assertEqual(terms.index("□"), [0, 2, 1][i])
            a, b = [int(x) for x in terms if x != "□"]
            answer = a + b if i == 1 else b - a
            if i == 1:
                self.page.evaluate("Math.random = () => 0.99")
            self.find("#answers").get_by_text(str(answer), exact=True).click()
            expect(self.find("#earned")).to_have_text("★" * (i+1) + "☆" * (4-i))

    def test_kuulamine_sajani(self):
        self.find("#back").click()
        self.page.evaluate("Math.random = () => 0.99999")
        self.find("#game11").click()
        self.page.wait_for_function("document.querySelector('audio').currentTime > 0")
        self.assertTrue(self.page.evaluate("document.querySelector('audio').src.endsWith(clips[99])"))
        choices = self.find("#answers button")
        self.assertEqual(sorted(map(int, choices.all_text_contents())), [97, 98, 99, 100])
        self.find("#answers").get_by_text("100", exact=True).click()
        expect(self.find("#earned")).to_have_text("★☆☆☆☆")

    def test_arvude_heli(self):
        # Kõik sada arvsõna peavad töötama ka ilma võrguühenduseta.
        self.assertEqual(self.page.evaluate("new Set(clips).size"), 100)
        lengths = self.page.evaluate("""async () => {
            const ctx = new AudioContext()
            const times = []
            for (const clip of clips) {
                const bytes = Uint8Array.from(atob(clip), c => c.charCodeAt(0))
                const audio = await ctx.decodeAudioData(bytes.buffer)
                times.push(audio.getChannelData(0).some(v => Math.abs(v) > 0.02)
                    ? audio.duration : 0)
            }
            await ctx.close()
            return times
        }""")
        self.assertEqual(len(lengths), 100)
        for number, seconds in enumerate(lengths, 1):
            self.assertTrue(0.3 < seconds < 4, (number, seconds))

        self.find("#back").click()
        self.find("#game11").click()
        self.page.wait_for_function("document.querySelector('audio').currentTime > 0")
        self.page.wait_for_function("document.querySelector('audio').ended")
        self.page.get_by_text("KUULA UUESTI").press("Enter")
        self.page.wait_for_function("!document.querySelector('audio').paused && document.querySelector('audio').currentTime > 0")

    def test_uued_mangud(self):
        self.find("#back").click()
        expect(self.find("#tiles button")).to_have_count(15)
        expect(self.find("#tiles")).not_to_contain_text("MÄLUMÄNG")
        expect(self.find("#game12")).to_contain_text("TEKSTÜLESANNE")
        expect(self.find("#game13")).to_contain_text("LEIA REEGEL")
        expect(self.find("#game14")).to_contain_text("ÕPETAJA SEADED")
        self.page.set_viewport_size(dict(width=320, height=568))
        self.page.evaluate("Math.random = () => 0")
        for game in range(4, 14):
            self.find(f"#game{game}").click()
            expect(self.find("#play")).to_be_visible()
            if game == 12:
                expect(self.find("#instruction")).to_have_text("KIRJUTA MÕLEMA TEHTE TULEMUS JA LÕPPVASTUS.")
                expect(self.find("#task .word-story")).to_be_visible()
                expect(self.find("#task .word-answer")).to_have_count(3)
                expect(self.find("#tip")).to_be_hidden()
                expect(self.find("#advice")).to_be_empty()
                for width, height in ((320, 568), (568, 320)):
                    self.page.set_viewport_size(dict(width=width, height=height))
                    overflow = self.page.evaluate("[document.documentElement.scrollWidth-innerWidth,document.documentElement.scrollHeight-innerHeight]")
                    self.assertEqual(overflow[0], 0)
                    if width > height:
                        self.find("#final-answer").scroll_into_view_if_needed()
                        expect(self.find("#final-answer")).to_be_visible()
                        self.find("#word-check").scroll_into_view_if_needed()
                        expect(self.find("#word-check")).to_be_visible()
                    else:
                        self.assertEqual(overflow[1], 0)
            elif game == 7:
                expect(self.find("#task i")).to_have_count(1)
                expect(self.find("#answers button")).to_have_count(4, timeout=11000)
                expect(self.find("#task i")).to_have_count(0)
                self.find("#answers").get_by_text("1", exact=True).click()
            elif game == 10:
                self.find("#answers button").click()
                expect(self.find("#result")).to_contain_text("VALE")
                self.page.get_by_label("ÜHELINE JÄRGU NUMBER").fill("1")
                self.find("#answers button").click()
            elif game == 8:
                for value in (2, 3, 4):
                    self.find("#answers").get_by_text(str(value), exact=True).click()
            elif game == 13:
                visible = list(map(int, re.findall(r"\d+", self.find("#task").inner_text())))
                mode = self.find("#variant").input_value()
                if mode == "KAHEKORDISTA":
                    answer = visible[-1] * 2
                else:
                    gap = int(re.findall(r"\d+", self.find("#advice").text_content())[0])
                    answer = visible[-1] + gap if mode == "EDASI" else visible[-1] - gap
                self.find("#answers").get_by_text(str(answer), exact=True).click()
            else:
                value = {4: 1, 5: "=", 6: 1, 9: 1, 11: 1}[game]
                self.find("#answers").get_by_text(str(value), exact=True).click()
            if game != 12:
                expect(self.find("#earned")).to_have_text("★☆☆☆☆")
            self.find("#back").click()
            expect(self.find("#lobby")).to_be_visible()
    def test_tekstulesannete_teemad(self):
        self.find("#back").click()
        self.page.evaluate("Math.random=()=>0")
        self.find("#game12").click()
        scenarios = (
            ("MANDARIIN", "MITU MANDARIINI JÄI IDAL ALLES?", "IDAL JÄI ALLES ", " MANDARIIN.", " MANDARIINI.", 20),
            ("MÄNGUVÄLJAK", "MITU LAST JÄI MÄNGUVÄLJAKULE?", "MÄNGUVÄLJAKULE JÄI ", " LAPS.", " LAST.", 12),
            ("KATI KARBIS", "MITU KLEEPSU JÄI KATI KARPI?", "KATI KARPI JÄI ", " KLEEPS.", " KLEEPSU.", 100),
            ("VAAGN", "MITU PIPARKOOKI JÄI VAAGNALE?", "VAAGNALE JÄI ", " PIPARKOOK.", " PIPARKOOKI.", 50),
            ("PARKLAS", "MITU AUTOT JÄI PARKLASSE?", "PARKLASSE JÄI ", " AUTO.", " AUTOT.", 50),
            ("PÕRANDAL", "MITU KLOTSI JÄI PÕRANDALE?", "PÕRANDALE JÄI ", " KLOTS.", " KLOTSI.", 50),
            ("RAAMATUKOGU LAOS", "MITU RAAMATUT JÄI RAAMATUKOGU LATTU?", "RAAMATUKOGU LATTU JÄI ", " RAAMAT.", " RAAMATUT.", 9999),
            ("KOOLI LAOS", "MITU PLIIATSIT JÄI KOOLI LATTU?", "KOOLI LATTU JÄI ", " PLIIATS.", " PLIIATSIT.", 9999),
            ("ÕUNAKASTIS", "MITU ÕUNA JÄI KASTI?", "KASTI JÄI ", " ÕUN.", " ÕUNA.", 100),
        )
        for index, (context, question, prefix, singular, plural, limit) in enumerate(scenarios):
            if index == 5:
                summary = self.find("#result")
                expect(summary).to_contain_text("ÜLESANDEID KOKKU: 5.")
                expect(summary).not_to_contain_text("1. TEHE:")
                expect(summary).not_to_contain_text("LÕPPVASTUS:")
                self.page.evaluate("Math.random=()=>0.5")
                self.find("#again").click()
            elif index:
                expect(self.find("#result")).to_have_text("")
            story = self.find("#task .word-story")
            expect(story).to_contain_text(context)
            expect(story).to_contain_text(question)
            self.assertTrue(story.inner_text().endswith("?"))
            start, added, given = map(int, re.findall(r"\d+", story.inner_text()))
            after = start + added
            remaining = after - given
            self.assertLessEqual(after, limit)
            first = self.find("#step-one-result")
            second = self.find("#step-two-result")
            final = self.find("#final-answer")
            first.fill(str(after))
            second.fill(str(remaining))
            final.fill(str(remaining))
            self.find("#word-check").click()
            expect(self.find("#result")).to_contain_text(f"1. TEHE: {start} + {added} = {after}.")
            expect(self.find("#result")).to_contain_text(f"2. TEHE: {after} − {given} = {remaining}.")
            expect(self.find("#result")).to_contain_text(f"LÕPPVASTUS: {prefix}{remaining}{singular if remaining == 1 else plural}")
            self.find("#word-next").click()

    def test_tekstulesanne_kirjutamine(self):
        self.find("#back").click()
        self.find("#game14").click()
        self.find("[name=lengthChoice]").select_option("3")
        self.find("#preferences .primary").click()
        self.find("#game12").click()
        for round_number in range(3):
            if round_number:
                expect(self.find("#result")).to_have_text("")
            first = self.find("#step-one-result")
            story = self.find("#task .word-story").inner_text()
            start, added, given = map(int, re.findall(r"\d+", story))
            after = start + added
            remaining = after - given
            second = self.find("#step-two-result")
            final = self.find("#final-answer")
            if round_number == 0:
                first.fill(str(after - 1))
                second.fill(str(remaining))
                final.fill(str(remaining))
                self.find("#word-check").click()
                expect(self.find("#result")).to_have_text("KONTROLLI ESIMEST TEHET.")
            first.fill(str(after))
            expect(self.find("#carried-value")).to_have_text(str(after))
            second.fill(str(remaining))
            final.fill(str(remaining))
            expect(first).to_have_value(str(after))
            expect(second).to_have_value(str(remaining))
            expect(final).to_have_value(str(remaining))
            self.find("#word-check").click()
            expect(self.find("#result")).to_contain_text(f"1. TEHE: {start} + {added} = {after}.")
            expect(self.find("#result")).to_contain_text(f"2. TEHE: {after} − {given} = {remaining}.")
            if "MANDARIIN" in story:
                prefix, singular, plural = "IDAL JÄI ALLES ", " MANDARIIN.", " MANDARIINI."
            elif "MÄNGUVÄLJAK" in story:
                prefix, singular, plural = "MÄNGUVÄLJAKULE JÄI ", " LAPS.", " LAST."
            else:
                prefix, singular, plural = "KATI KARPI JÄI ", " KLEEPS.", " KLEEPSU."
            expect(self.find("#result")).to_contain_text(f"LÕPPVASTUS: {prefix}{remaining}{singular if remaining == 1 else plural}")
            expect(self.find("#word-next")).to_have_text("VAATA KOKKUVÕTET" if round_number == 2 else "JÄRGMINE ÜLESANNE")
            self.find("#word-next").press("Enter")

            expect(self.find("#earned")).to_have_text("★" * (round_number + 1) + "☆" * (2 - round_number))
        expect(self.find("#result")).to_contain_text("ESIMESEL KATSEL LAHENDASID ÕIGESTI 2 ÜLESANNET.")
        expect(self.find("#result")).to_contain_text("ÜLESANDEID KOKKU: 3.")
        expect(self.find("#result")).not_to_contain_text("1. TEHE:")
        expect(self.find("#result")).not_to_contain_text("LÕPPVASTUS:")
        self.page.set_viewport_size(dict(width=568, height=320))
        self.assertEqual(self.page.evaluate("[document.documentElement.scrollWidth-innerWidth,document.documentElement.scrollHeight-innerHeight]"), [0, 0])
    def test_vastuse_aeg(self):
        self.page.clock.install()
        self.page.evaluate("Math.random=()=>0")
        for seconds in (0, 10, 3):
            self.find("#back").click()
            self.find("#game14").click()
            delay = self.find("[name=wordDelay]")
            if not seconds:
                expect(delay).to_have_value("0")
            delay.select_option(str(seconds))
            self.find("#preferences .primary").click()
            self.find("#game12").click()
            for field, value in zip(self.find(".word-answer").all(), ("2", "1", "1")):
                field.fill(value)
            self.find("#word-check").click()
            self.page.clock.fast_forward(seconds * 1000 - 1000 if seconds else 60000)
            expect(self.find("#result")).to_contain_text("LÕPPVASTUS:")
            if seconds == 10:
                self.page.clock.fast_forward(1100)
            else:
                self.find("#word-next").click()
                self.page.clock.fast_forward(5000)
            expect(self.find("#result")).to_have_text("")
            expect(self.find("#word-check")).to_be_visible()

    def test_mullide_vaartused(self):
        self.choose(9999)
        for disk_view in (False, True):
            if disk_view:
                self.find("#diskToggle").click()
            for place in range(4):
                dots = self.find(f".place-{place} .dots > i.on")
                expect(dots).to_have_count(9)
                self.assertEqual(dots.evaluate_all(
                    """dots => dots.map(dot => getComputedStyle(dot,'::before').content)"""
                ), [f'"{10**place}"'] * 9)
            for width, height in ((320, 568), (568, 320), (1280, 720)):
                self.page.set_viewport_size(dict(width=width, height=height))
                expect(self.find("#plus")).to_be_in_viewport(ratio=1)
                self.assertTrue(self.page.evaluate(
                    "document.documentElement.scrollWidth <= innerWidth && document.documentElement.scrollHeight <= innerHeight"))

    def test_neljakohalised(self):
        self.find("#back").click()
        self.find("#game14").click()
        self.find("[name=cap]").select_option("9999")
        self.find("[name=difficulty]").select_option("3")
        self.find("#preferences .primary").click()
        self.find("#game0").click()
        expect(self.find("#rangeChoice")).to_have_value("9999")
        self.choose(9999)
        expect(self.find("#word")).to_have_text("üheksa tuhat üheksasada üheksakümmend üheksa")
        expect(self.find("#hint")).to_have_text("9 000 + 900 + 90 + 9 = 9 999")
        expect(self.find(".place-3 .place-value")).to_have_text("9 × 1 000 = 9 000")
        self.find("#directNumber").fill("10000")
        expect(self.find("#directNumber")).to_have_attribute("aria-invalid", "true")
        self.find("#directNumber").blur()
        self.page.evaluate("Math.random=()=>0.99999")
        self.switch_game(10)
        fields = self.find("#task input")
        for i in range(4):
            fields.nth(i).fill("9")
        self.find("#answers button").click()
        expect(self.find("#result")).to_contain_text("9999")
        self.switch_game(6)
        expect(self.find("#variant")).to_have_value("KUNI 9999")
        expect(self.find("#task")).to_contain_text("9999")
        self.switch_game(5)
        expect(self.find("#task")).to_contain_text("9999")

    def test_seaded(self):
        self.find("#back").click()
        self.find("#game14").click()
        self.find("[name=lengthChoice]").select_option("3")
        self.find("[name=cap]").select_option("50")
        self.find("[name=help]").uncheck()
        self.find("#preferences .primary").click()
        self.find("#game5").click()
        expect(self.find("#tip")).to_be_hidden()
        for i in range(3):
            expect(self.find("#answers")).not_to_have_attribute("inert", "")
            a, b = map(int, self.find("#task").inner_text().split("□"))
            self.find("#answers button").nth(0 if a < b else 2 if a > b else 1).click()
        expect(self.find("#again")).to_be_visible()
        expect(self.find("#earned")).to_have_text("★★★")
        self.find("#back").click()
        self.find("#game0").click()
        expect(self.find("#rangeChoice")).to_have_value("50")
        self.start_prediction()
        expect(self.find("#clue")).to_be_hidden()
        expect(self.find("#challengeProgress")).to_have_text("SAMM 1 / 3")

    def test_kiirus(self):
        self.page.clock.install()
        buttons = self.find("#speeds button")
        expect(buttons.nth(2)).to_have_attribute("aria-pressed", "true")
        buttons.first.click()
        self.find("#go").click()
        self.page.clock.run_for(4200)
        expect(self.find("#num")).to_have_text("1")
        self.page.clock.run_for(900)
        expect(self.find("#num")).to_have_text("2")
        buttons.last.click()
        self.page.clock.run_for(1050)
        self.assertIn(self.find("#num").inner_text(), ("7", "8"))
        expect(self.find("#speeds [aria-pressed=true]")).to_have_count(1)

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
                    if mode in ("liitmine", "lahutamine"):
                        expect(self.find("#groups")).to_be_in_viewport(ratio=1)
                    else:
                        number = self.find("#num").bounding_box()
                        panel = self.find("aside").bounding_box()
                        self.assertAlmostEqual(number["x"] + number["width"] / 2,
                                               panel["x"] + panel["width"] / 2, delta=1)
                        expect(self.find("#board")).to_be_in_viewport(ratio=1)
                    expect(self.find("#plus" if mode == "loendur" else "#checkAnswer")).to_be_in_viewport(ratio=1)

        self.find("#rangeChoice").select_option("9999")
        self.choose(777)
        check_fit("loendur")
        self.start_prediction()
        check_fit("ennustus")
        self.page.set_viewport_size(dict(width=320, height=568))
        self.find("#keys button").first.click()
        self.find("#keys button[aria-label^=Kustuta]").click()
        expect(self.find("#guess")).to_have_value("")
        self.find("#keys button").first.click()
        self.find("#checkAnswer").click()
        expect(self.find("#feedback")).to_contain_text("1 on vale")
        check_fit("tagasiside")
        self.find("#finishExercise").click()
        self.switch_game(2)
        self.find("#limits button[type=submit]").click()
        self.find("#guess").fill("99")
        self.find("#checkAnswer").click()
        check_fit("liitmine")
        self.switch_game(3)
        self.find("#limits div button").last.click()
        self.page.evaluate("Math.random = () => 0.99999")
        self.find("#limits button[type=submit]").click()
        self.find("#clue").click()
        check_fit("lahutamine")

    def start_prediction(self, limit=50):
        self.switch_game(1)
        self.find(f'#predictionRange button[value="{limit}"]').click()
        expect(self.find("#guess")).to_be_editable()

    def test_ennustamise_piirid(self):
        self.page.evaluate("""() => {
            const generate = makeQuestions
            makeQuestions = limit => {
                let i = 0
                return generate(limit, () => limit===9999 ? .99999 : i++ ? 0 : .99999)
            }
        }""")
        for limit in (10, 20, 50, 100, 9999):
            self.start_prediction(limit)
            expect(self.find("#num")).to_have_text("9 998" if limit==9999 else str(limit-1))
            for digit in str(limit):
                self.find("#keys").get_by_text(digit, exact=True).click()
            self.find("#checkAnswer").click()
            expect(self.find("#num")).to_have_text("9 999" if limit==9999 else str(limit))
            self.find("#finishExercise").click()

    def check_round_end(self):
        expect(self.find("#newChallenge")).to_be_visible()
        for selector in ("#challengeTitle", "#groups", "#board", "#num", "#guessForm"):
            expect(self.find(selector)).to_be_hidden()
        self.assertIn("ESIMESEL KATSEL LAHENDASID ÕIGESTI", self.find("#feedback").inner_text())
        self.assertIn("ÜLESANDEID KOKKU:", self.find("#feedback").inner_text())
        expect(self.find("#stars")).to_have_text("★★★★★")

    def test_ennustus(self):
        self.start_prediction()
        expect(self.find("#plus")).to_be_hidden()
        guess = self.find("#guess")
        check = self.find("#checkAnswer")
        for value in ("", "1.5", "-1", "100"):
            guess.fill(value)
            expect(check).to_be_disabled()
        seen = []
        for step in range(1, 6):
            expect(guess).to_be_editable()
            current = int(self.find("#num").text_content())
            self.assertTrue(1 <= current < 50)
            self.assertNotIn(current, seen)
            if seen:
                self.assertGreater(abs(current - seen[-1]), 1)
            seen.append(current)
            answer = current + 1
            guess.fill("1")
            check.click()
            expect(self.find("#feedback")).to_have_text("✗ 1 on vale. Proovi uuesti!")
            expect(self.find("#num")).to_have_text(str(answer - 1))
            expect(self.find("#challengeProgress")).to_have_text(f"SAMM {step} / 5")
            guess.fill(str(answer))
            check.click()
            expect(self.find("#num")).to_have_text(str(answer))
            expect(self.find("#feedback")).to_have_text(f"✓ Õige! {answer}")
            expect(check).to_be_disabled()
        self.assertTrue(any(x % 10 == 9 for x in seen))
        expect(self.find("#challengeProgress")).to_have_text("VIIS SAMMU TEHTUD.")
        self.check_round_end()
        self.find("#newChallenge").click()
        expect(guess).to_be_editable()
        self.find("#finishExercise").click()
        expect(self.find("#plus")).to_be_visible()
        expect(self.find("#go")).to_be_enabled()

    def test_summa_piir(self):
        self.page.set_viewport_size(dict(width=320, height=568))
        expect(self.find("#switchGame")).to_have_text("LOENDAMINE")
        self.switch_game(2)
        expect(self.find("#challenge")).to_be_hidden()
        self.find("#cancelLimit").click()
        expect(self.find("#challenge")).to_be_hidden()
        expect(self.find("#switchGame")).to_have_text("LOENDAMINE")
        self.page.evaluate("Math.random = () => 0.99999")
        for maximum in (2, 37, 100):
            self.switch_game(2)
            if maximum == 100:
                self.find("#limits div button").last.click()
            else:
                self.find("#limit").fill(str(maximum))
            expect(self.find("#limitValue")).to_have_text(str(maximum))
            self.find("#limits button[type=submit]").click()
            expect(self.find("#challengeTitle")).to_have_text(f"{maximum-1} + 1 = ?")
            for digit in str(maximum):
                self.find("#keys").get_by_text(digit, exact=True).click()
            self.find("#checkAnswer").click()
            expect(self.find("#feedback")).to_contain_text(f"Õige! {maximum-1} + 1 = {maximum}")
            self.find("#finishExercise").click()

    def test_lahutamine(self):
        self.switch_game(3)
        self.page.evaluate("Math.random = () => 0.99999")
        self.find("#limits button[type=submit]").click()
        guess = self.find("#guess")
        for step in range(5):
            expect(guess).to_be_editable()
            title = self.find("#challengeTitle").text_content()
            a, b = map(int, title.split(" =")[0].split(" − "))
            self.assertTrue(1 <= b <= a <= 10)
            if step == 0:
                self.assertEqual(a - b, 0)
                self.page.evaluate("Math.random = () => 0.6")
            expect(self.find("#groups i")).to_have_count(a)
            expect(self.find("#groups .removed")).to_have_count(b)
            guess.fill("99")
            guess.press("Enter")
            expect(self.find("#feedback")).to_contain_text("vale")
            expect(self.find("#challengeTitle")).to_have_text(title)
            guess.fill(str(a - b))
            guess.press("Enter")
            expect(self.find("#feedback")).to_have_text(f"✓ Õige! {a} − {b} = {a-b}. VAHE ON {a-b}.")
        expect(self.find("#stars")).to_have_text("★★★★★")
        self.check_round_end()
        self.find("#newChallenge").click()
        expect(self.find("#challengeTitle")).to_contain_text("−")
        self.find("#finishExercise").click()
        expect(self.find("#num")).to_have_text("1")

    def test_viiesed_ryhmad(self):
        self.page.set_viewport_size(dict(width=320, height=568))
        self.page.evaluate("Math.random = () => 0.99")
        self.switch_game(2)
        self.find("#limits div button").last.click()
        self.find("#limits button[type=submit]").click()
        self.find("#clue").click()
        dots = self.find("#groups .pile").first.locator("i")
        expect(dots).to_have_count(99)
        expect(dots.nth(4)).to_have_css("outline-style", "none")
        x = [dots.nth(i).bounding_box()["x"] for i in (3, 4, 5, 10, 15)]
        self.assertGreater(x[2] - x[1], x[1] - x[0])
        self.assertEqual(x[2], x[4])
        self.assertLess(x[3], x[0])

    def test_liitmine(self):
        self.switch_game(2)
        self.find("#limits button[type=submit]").click()
        guess = self.find("#guess")
        for step in range(5):
            expect(guess).to_be_editable()
            title = self.find("#challengeTitle").text_content()
            a, b = map(int, title.split(" =")[0].split(" + "))
            self.assertTrue(a > 0 and b > 0 and a + b <= 10)
            expect(self.find("#groups .pile").first.locator("i")).to_have_count(a)
            expect(self.find("#groups .pile").last.locator("i")).to_have_count(b)
            guess.fill("0")
            guess.press("Enter")
            expect(self.find("#feedback")).to_contain_text("0 on vale")
            expect(self.find("#challengeTitle")).to_have_text(title)
            guess.fill(str(a + b))
            guess.press("Enter")
            expect(self.find("#groups .pile")).to_have_count(1)
            expect(self.find("#groups i")).to_have_count(a + b)
            expect(self.find("#stars")).to_have_text("★" * (step+1) + "☆" * (4-step))
            expect(self.find("#feedback")).to_have_text(f"✓ Õige! {a} + {b} = {a+b}. SUMMA ON {a+b}.")
        self.check_round_end()
        self.find("#finishExercise").click()
        expect(self.find("#challenge")).to_be_hidden()
        expect(self.find("#switchGame")).to_have_text("LOENDAMINE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
