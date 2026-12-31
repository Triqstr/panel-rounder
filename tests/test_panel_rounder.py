"""Tests for Panel Rounder. They only do sums and never touch your real panels.

Run them from the project folder:  python3 -m unittest discover tests -v
"""
import importlib.util
import os
import sys
import unittest
from importlib.machinery import SourceFileLoader

sys.dont_write_bytecode = True
APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "panel-rounder")
loader = SourceFileLoader("panel_rounder", APP)
app = importlib.util.module_from_spec(importlib.util.spec_from_loader("panel_rounder", loader))
loader.exec_module(app)

SCREEN = (0, 0, 1920, 1080)  # left, top, width, height
NO_MARGINS = {"left": 0, "right": 0, "top": 0, "bottom": 0}
ALL_CORNERS = ["tl", "tr", "br", "bl"]


class FloatingPosition(unittest.TestCase):
    """A position holds the centre of the panel. p=0 means floating."""

    def test_bottom_panel_moves_up(self):
        # 1080 - 10 gap - 48 panel = top at 1022, so the centre is 1046.
        self.assertEqual(app.floating("p=10;x=956;y=1035", "bottom", 10, 48, SCREEN),
                         "p=0;x=960;y=1046")

    def test_top_panel_moves_down(self):
        self.assertEqual(app.floating("p=9;x=960;y=0", "top", 10, 48, SCREEN),
                         "p=0;x=960;y=34")

    def test_left_and_right_panels_move_inwards(self):
        self.assertEqual(app.floating("p=7;x=0;y=0", "left", 10, 48, SCREEN),
                         "p=0;x=34;y=540")
        self.assertEqual(app.floating("p=3;x=0;y=0", "right", 10, 48, SCREEN),
                         "p=0;x=1886;y=540")

    def test_panel_in_a_corner_stays_at_that_end(self):
        self.assertEqual(app.floating("p=4;x=0;y=0", "bottom", 10, 48, SCREEN),
                         "p=0;x=1919;y=1046")

    def test_second_monitor(self):
        self.assertEqual(app.floating("p=10;x=2500;y=1000", "bottom", 10, 48,
                                      (1920, 0, 1280, 1080)),
                         "p=0;x=2560;y=1046")


class Margins(unittest.TestCase):
    """Margins keep windows clear of a floating panel."""

    def test_floating_sets_a_margin_and_remembers_the_old_one(self):
        now = dict(NO_MARGINS, bottom=5)
        changes, remember = app.plan_margins({"bottom": 58}, now, {})
        self.assertEqual(changes, {"bottom": 58})
        self.assertEqual(remember, {"bottom": {"old": 5, "set": 58}})

    def test_turning_floating_off_puts_the_old_margin_back(self):
        now = dict(NO_MARGINS, bottom=58)
        changes, remember = app.plan_margins({}, now, {"bottom": {"old": 5, "set": 58}})
        self.assertEqual(changes, {"bottom": 5})
        self.assertEqual(remember, {})

    def test_applying_twice_changes_nothing(self):
        now = dict(NO_MARGINS, bottom=58)
        ours = {"bottom": {"old": 5, "set": 58}}
        self.assertEqual(app.plan_margins({"bottom": 58}, now, ours), ({}, ours))

    def test_a_margin_the_user_changed_is_left_alone(self):
        now = dict(NO_MARGINS, bottom=100)
        changes, remember = app.plan_margins({}, now, {"bottom": {"old": 5, "set": 58}})
        self.assertEqual((changes, remember), ({}, {}))


class SettingsFile(unittest.TestCase):
    def test_settings_survive_saving_and_loading(self):
        settings = {2: {"radius": 20, "corners": ALL_CORNERS, "gap": 10,
                        "home": "p=10;x=956;y=1035", "at": "p=0;x=960;y=1046"}}
        margins = {"bottom": {"old": 0, "set": 58}}
        css = app.build_css("", settings, margins)
        self.assertEqual(app.parse_settings(css), settings)
        self.assertEqual(app.parse_margins(css), margins)

    def test_settings_from_version_1_3_still_load(self):
        css = (app.BEGIN + '\n/* settings: {"2": {"radius": 31, "corners": ["tl"]}} */\n'
               + app.END + "\n")
        self.assertEqual(app.parse_settings(css),
                         {2: {"radius": 31, "corners": ["tl"], "gap": 0}})
        self.assertEqual(app.parse_margins(css), {})

    def test_floating_without_rounding_adds_no_rounding_rule(self):
        css = app.build_css("", {1: {"radius": 0, "corners": ALL_CORNERS, "gap": 10}})
        self.assertNotIn("border-radius", css)
        self.assertEqual(app.parse_settings(css)[1]["gap"], 10)

    def test_everything_off_leaves_only_the_users_own_css(self):
        mine = "button { color: red; }\n"
        css = app.build_css(mine, {1: {"radius": 9, "corners": ALL_CORNERS, "gap": 9}})
        self.assertIn(mine, css)
        self.assertEqual(
            app.build_css(css, {1: {"radius": 0, "corners": ALL_CORNERS, "gap": 0}}), mine)


if __name__ == "__main__":
    unittest.main()
