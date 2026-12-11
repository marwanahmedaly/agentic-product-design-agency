"""Proves the design linter catches seeded defects (scenario S5) and passes the clean fixture.
Run from departments/product-design:  python -m unittest discover -s tests"""
import shutil, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import design_lint

GOOD = HERE / "fixtures" / "good"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()); self.ws = self.tmp / "ws"
        shutil.copytree(GOOD, self.ws)

    def tearDown(self): shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, rel, old, new, count=1):
        p = self.ws / rel; s = p.read_text(encoding="utf-8")
        self.assertIn(old, s, f"fixture drift: {old!r} not in {rel}")
        p.write_text(s.replace(old, new, count), encoding="utf-8")

    def errors(self, final=False):
        rep, _ = design_lint.lint(self.ws, final=final)
        return "\n".join(rep.errors)

    def assertCaught(self, needle, final=False):
        errs = self.errors(final)
        self.assertIn(needle, errs, f"linter missed seeded defect; got:\n{errs or '(no errors)'}")


class LintTest(Base):
    def test_clean_fixture_passes(self): self.assertEqual(self.errors(), "")

    def test_low_contrast(self):
        self.edit("design-system/tokens.json", '"text": "#1a1a2e"', '"text": "#bbbbbb"')
        self.assertCaught("contrast text on bg")

    def test_missing_label(self):
        self.edit("mockups/S-02.html", '<label for="slot">Time</label>', "")
        self.assertCaught("has no label")

    def test_missing_error_state_section(self):
        self.edit("mockups/S-02.html", '<section data-state="error">', '<section data-state="oops">')
        self.assertCaught("missing <section data-state='error'>")

    def test_uncovered_must_requirement(self):
        with open(self.ws / "03_requirements.md", "a", encoding="utf-8") as f:
            f.write("### R-003 Cancel\nSource: D-03\nPriority: must\nAcceptance:\n- [ ] x\n")
        self.assertCaught("R-003 is not covered")

    def test_external_reference(self):
        self.edit("mockups/S-01.html", '<link rel="stylesheet" href="../design-system/tokens.css">',
                  '<link rel="stylesheet" href="https://cdn.example.com/x.css">')
        self.assertCaught("external reference")

    def test_copy_text_differs(self):
        self.edit("mockups/S-01.html", ">Book appointment<", ">Submit<")
        self.assertCaught("text differs from deck")

    def test_unknown_copy_key(self):
        self.edit("mockups/S-01.html", 'data-copy="home.book"', 'data-copy="home.nope"')
        self.assertCaught("not in 05_content.md")

    def test_screen_cites_unknown_requirement(self):
        self.edit("04_screens.md", "Requirements: R-001\n", "Requirements: R-001, R-099\n")
        self.assertCaught("unknown R-099")

    def test_state_not_addressed(self):
        self.edit("04_screens.md", "States: default, empty: n/a (always has slots), loading, error (slot taken)",
                  "States: default, loading, error (slot taken)")
        self.assertCaught("does not address state 'empty'")

    def test_placeholder_text(self):
        self.edit("mockups/S-02.html", "<p>Loading slots</p>", "<p>Lorem ipsum dolor</p>")
        self.assertCaught("placeholder")

    def test_data_req_mismatch(self):
        self.edit("mockups/S-02.html", 'data-req="R-001"', 'data-req="R-002"')
        self.assertCaught("data-req")

    def test_pattern_card_single_example(self):
        self.edit("02_patterns/P-01-sticky-action.md", "- https://example.org/b (product B, evidence: observed)\n", "")
        self.assertCaught("at least 2 example URLs")

    def test_image_without_alt(self):
        self.edit("mockups/S-02.html", "<main>", '<main><img src="a.svg">')
        self.assertCaught("<img> without alt")

    def test_hardcoded_colour(self):
        self.edit("mockups/S-01.html", "color:var(--color-text)", "color:#123456")
        self.assertCaught("hard-coded colour")

    def test_final_requires_handoff_files(self):
        self.assertCaught("required handoff file missing", final=True)

    def test_empty_button_text(self):
        self.edit("mockups/S-02.html", "<main>", '<main><button></button>')
        self.assertCaught("no text or aria-label")

    # --- v2 rules ---
    def test_state_without_main(self):
        self.edit("mockups/S-02.html", '<section data-state="loading"><main><h1>Choose a time</h1><p>Loading slots</p></main>',
                  '<section data-state="loading"><div><h1>Choose a time</h1><p>Loading slots</p></div>')
        self.assertCaught("state 'loading' needs exactly one <main>")

    def test_state_without_heading(self):
        self.edit("mockups/S-02.html", '<main><h1>Choose a time</h1><p>Loading slots</p>', '<main><p>Loading slots</p>')
        self.assertCaught("state 'loading' needs exactly one level-1 heading")

    def test_role_heading_counts_as_h1(self):
        self.edit("mockups/S-02.html", '<main><h1>Choose a time</h1><p>Loading slots</p>',
                  '<main><div role="heading" aria-level="1">Choose a time</div><p>Loading slots</p>')
        self.assertNotIn("state 'loading'", self.errors())

    def test_two_headings_in_one_state(self):
        self.edit("mockups/S-02.html", '<main><h1>Choose a time</h1><p>Loading slots</p>', '<main><h1>A</h1><h1>B</h1><p>Loading slots</p>')
        self.assertCaught("state 'loading' needs exactly one level-1 heading")

    def test_radio_role_on_link(self):
        self.edit("mockups/S-01.html", '<a class="btn" href="S-02.html"', '<a class="btn" role="radio" href="S-02.html"')
        self.assertCaught("role=radio")

    def test_checkbox_role_on_link(self):
        self.edit("mockups/S-01.html", '<a class="btn" href="S-02.html"', '<a class="btn" role="checkbox" href="S-02.html"')
        self.assertCaught("role=checkbox")

    def test_script_src_forbidden(self):
        self.edit("mockups/S-01.html", "</head>", '<script src="a.js"></script></head>')
        self.assertCaught("<script src> is not allowed")

    def test_script_network_forbidden(self):
        self.edit("mockups/S-01.html", "</head>", "<script>fetch('/x')</script></head>")
        self.assertCaught("forbidden API")

    def test_script_storage_forbidden(self):
        self.edit("mockups/S-01.html", "</head>", "<script>localStorage.setItem('a','b')</script></head>")
        self.assertCaught("forbidden API")

    def test_script_url_rewrite_forbidden(self):
        self.edit("mockups/S-01.html", "</head>", "<script>location.search = '?a=1'</script></head>")
        self.assertCaught("forbidden API")

    def _bilingual(self, ar_attr):
        deck = self.ws / "05_content.md"; out = []
        for line in deck.read_text(encoding="utf-8").splitlines():
            c = [x.strip() for x in line.strip().strip("|").split("|")] if line.startswith("|") else []
            if c and c[0] == "key": line = "| key | text | ar | notes |"
            elif c and c[0].startswith("---"): line = "|---|---|---|---|"
            elif len(c) == 3 and c[0] == "home.book": line = f"| {c[0]} | {c[1]} | احجز موعدا | {c[2]} |"
            elif len(c) == 3: line = f"| {c[0]} | {c[1]} |  | {c[2]} |"
            out.append(line)
        deck.write_text(chr(10).join(out) + chr(10), encoding="utf-8")
        self.edit("mockups/S-01.html", 'data-copy="home.book">', f'data-copy="home.book"{ar_attr}>')

    def test_missing_data_ar_caught(self):
        self._bilingual("")
        self.assertCaught("no data-ar although the deck has Arabic")

    def test_wrong_data_ar_caught(self):
        self._bilingual(' data-ar="خطأ"')
        self.assertCaught("data-ar for 'home.book' differs")

    def test_correct_data_ar_passes_that_check(self):
        self._bilingual(' data-ar="احجز موعدا"')
        self.assertEqual(self.errors(), "")

    def test_camelcase_key_accepted(self):
        deck = self.ws / "05_content.md"
        deck.write_text(deck.read_text(encoding="utf-8") + "| status.assignedNotConfirmed | Assigned | x |\n", encoding="utf-8")
        self.edit("mockups/S-01.html", 'data-copy="home.book">', 'data-copy="status.assignedNotConfirmed">')
        self.assertNotIn("not in 05_content.md", self.errors())

    def test_safe_inline_script_allowed(self):
        self.edit("mockups/S-01.html", "</head>", "<script>document.title = document.title;</script></head>")
        self.assertEqual(self.errors(), "")


BRIEF_OK = "# Brief\n## User outcomes (3 to 5)\nO-01 | books fast\nO-02 | sees what is next\nO-03 | trusts it\n## Risks\n- none\n"
REFSET_3 = "# Sources\n## Reference set (best in category)\n" + "".join(
    f"Product{i} | why it leads: top rated (https://example.com/{i}, evidence: reported)\n- home | https://example.com/{i}/home | default | excellent because: clear | weakest point: dense\n" for i in (1, 2, 3))
TEST_OK = '{"flow":"F-01","start":"mockups/S-01.html","steps":[{"do":"click","copy":"home.book","expect":{"screen":"S-02"}}]}'


class Fix9Test(Base):
    """Checks added 2026-12-07: outcomes, reference set, flow tests, clean handoff, task budgets."""
    def write(self, rel, text):
        p = self.ws / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")

    def warnings(self, final=False):
        rep, _ = design_lint.lint(self.ws, final=final)
        return "\n".join(rep.warnings)

    def with_outcomes(self):
        self.write("01_brief.md", BRIEF_OK)
        self.edit("03_requirements.md", "Source: D-01\n", "Source: D-01\nOutcome: O-01\n")
        self.edit("03_requirements.md", "Source: D-02\n", "Source: D-02\nOutcome: O-02, O-03\n")

    def test_brief_without_outcomes(self):
        self.write("01_brief.md", "# Brief\n## Risks\n- none\n")
        self.assertCaught("no '## User outcomes' section")

    def test_brief_with_too_few_outcomes(self):
        self.write("01_brief.md", "# Brief\n## User outcomes\nO-01 | a\nO-02 | b\n")
        self.assertCaught("needs 3 to 5 user outcomes")

    def test_outcomes_traced_passes(self):
        self.with_outcomes(); self.assertEqual(self.errors(), "")

    def test_requirement_without_outcome_line(self):
        self.write("01_brief.md", BRIEF_OK)
        self.assertCaught("R-001 has no Outcome line")

    def test_requirement_names_unknown_outcome(self):
        self.with_outcomes(); self.edit("03_requirements.md", "Outcome: O-01", "Outcome: O-09")
        self.assertCaught("unknown outcome O-09")

    def test_reference_set_too_small(self):
        self.write("02_sources.md", REFSET_3.replace("Product3 |", "- Product3 |"))
        self.assertCaught("Reference set names 2 product(s)")

    def test_reference_set_of_three_passes(self):
        self.write("02_sources.md", REFSET_3); self.assertEqual(self.errors(), "")

    def test_final_needs_a_flow_test_per_flow(self):
        self.assertCaught("no flow-tests folder", final=True)

    def test_flow_test_with_unknown_copy_key(self):
        self.write("flow-tests/index.json", '["F-01.json"]')
        self.write("flow-tests/F-01.json", TEST_OK.replace("home.book", "home.gone"))
        self.assertCaught("copy key 'home.gone' is not in 05_content.md")

    def test_valid_flow_test_passes(self):
        self.write("flow-tests/index.json", '["F-01.json"]'); self.write("flow-tests/F-01.json", TEST_OK)
        self.assertEqual(self.errors(), ""); self.assertNotIn("flow-tests", self.warnings())

    def test_review_ids_in_handoff(self):
        self.edit("04_flows.md", "Serves: R-001", "Serves: R-001 (fixed after W-12, see 08_rewalk_1.md)")
        self.assertEqual(self.errors(), "")                          # a warning while building ...
        self.assertIn("review id", self.warnings())
        self.assertCaught("review id", final=True)                   # ... an error in the final check

    def test_task_budget_disagrees_with_strategy(self):
        self.write("00_strategy.md", "# Strategy\nT1 | Book an appointment | 3 taps\n")
        self.edit("04_flows.md", "Serves: R-001", "Serves: R-001\nT1 takes 4 taps on this route.")
        self.assertIn("T1 given 4 here, but 00_strategy.md says 3", self.warnings())

    def test_shared_id_written_twice_is_flagged(self):
        self.write("01_assumptions.md", "# Assumptions\nA-01 | users have phones | not asked | affects: unknown\n")
        self.write("04_extra.md", "# Notes\n| A-01 | a different point |\nA-02 is mentioned, not defined\n")
        warnings = self.warnings()
        self.assertIn("A-01 is written as an entry on 2 lines", warnings)
        self.assertNotIn("A-02", warnings)

    def test_task_budget_table_row_is_read(self):
        self.write("00_strategy.md", "# Strategy\n| T1 | Book an appointment | 3 taps |\n")
        self.edit("04_flows.md", "Serves: R-001", "Serves: R-001\nT1 takes 4 taps on this route.")
        self.assertIn("T1 given 4 here, but 00_strategy.md says 3", self.warnings())

    def test_task_budget_ignores_other_units(self):
        self.write("00_strategy.md", "# Strategy\nT1 | Book an appointment | 3 taps\n")
        self.edit("04_flows.md", "Serves: R-001", "Serves: R-001\nT1 title is at most 30 characters, within 3 taps.")
        self.assertNotIn("T1 given", self.warnings())

    def test_board_image_needs_alt_and_source(self):
        self.write("02_moodboard/index.html", '<img src="https://x.test/a.png"><img src="local.png" alt="b">'
                   '<a href="https://x.test/a">a</a>')
        self.assertIn("1 images have no alt text", self.errors())
        self.assertIn("only 1 source links", self.errors())
        self.assertIn("not linked to their original URL", self.warnings())
        self.assertIn("slop list is missing", self.warnings())

    def test_good_board_and_tile_pass(self):
        self.write("02_moodboard/index.html", '<img src="https://x.test/a.png" alt="a"><a href="https://x.test/a">a</a>')
        self.write("02_slop_list.md", "# Slop list\n")
        self.write("06_style_tiles/dir-a.html", '<h2>Sources</h2><a href="https://x.test/a">a</a>')
        self.write("06_style_tiles/dir-b.html", '<h2>Type</h2>')
        out = self.errors() + self.warnings()
        self.assertNotIn("02_moodboard", out)
        self.assertNotIn("dir-a.html", out)
        self.assertIn("no Sources block", self.errors())


if __name__ == "__main__":
    unittest.main()
