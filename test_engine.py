"""Drives the real IBus engine class key by key, with IBus output calls recorded instead of sent."""
import unittest

try:
    import engine
    from gi.repository import IBus
except (ImportError, ValueError):  # no IBus typelib on this machine
    engine = None


@unittest.skipIf(engine is None, "IBus GObject bindings not installed")
class EngineTest(unittest.TestCase):
    def setUp(self):
        self.e = engine.AmharicaEngine()
        self.screen = ""   # committed text
        self.preedit = ""  # underlined pending letter
        self.passed = []   # keys handed back to the app
        self.e.commit_text = lambda t: setattr(self, "screen", self.screen + t.get_text())
        self.modes = []
        self.e.update_preedit_text_with_mode = lambda t, cur, vis, mode: (
            setattr(self, "preedit", t.get_text()), self.modes.append(mode))
        self.e.hide_preedit_text = lambda: setattr(self, "preedit", "")

    def press(self, keyval, state=0):
        if not self.e.do_process_key_event(keyval, 0, state):
            self.passed.append(keyval)

    def type(self, text):
        for ch in text:
            self.press(IBus.unicode_to_keyval(ch))

    def test_word_then_space(self):
        self.type("selam ")
        self.assertEqual(self.screen, "ሰላም")
        self.assertEqual(self.passed, [IBus.KEY_space])  # the app inserts the space itself
        self.assertEqual(self.preedit, "")

    def test_preedit_shows_pending_letter(self):
        self.type("su")
        self.assertEqual(self.preedit, "ሱ")
        self.assertEqual(self.screen, "")
        self.type("a")
        self.assertEqual(self.preedit, "ሷ")

    def test_backspace_edits_pending_letter_first(self):
        self.type("su")
        self.press(IBus.KEY_BackSpace)
        self.assertEqual(self.preedit, "ስ")
        self.press(IBus.KEY_BackSpace)
        self.assertEqual(self.preedit, "")
        self.press(IBus.KEY_BackSpace)  # nothing pending: the app deletes text
        self.assertEqual(self.passed, [IBus.KEY_BackSpace])

    def test_enter_commits_then_passes(self):
        self.type("xe")
        self.press(IBus.KEY_Return)
        self.assertEqual(self.screen, "አ")
        self.assertEqual(self.passed, [IBus.KEY_Return])

    def test_ctrl_shortcut_commits_and_passes(self):
        self.type("se")
        self.press(IBus.KEY_c, IBus.ModifierType.CONTROL_MASK)
        self.assertEqual(self.screen, "ሰ")
        self.assertEqual(self.passed, [IBus.KEY_c])

    def test_ctrl_digits_type_one_numeral_per_ctrl_hold(self):
        ctrl = IBus.ModifierType.CONTROL_MASK
        self.type("se")
        for kv in (IBus.KEY_2, IBus.KEY_0, IBus.KEY_2, IBus.KEY_6):
            self.press(kv, ctrl)
        self.assertEqual(self.screen, "ሰ")
        self.assertEqual(self.preedit, "፳፻፳፮")
        self.press(IBus.KEY_Control_L, ctrl | IBus.ModifierType.RELEASE_MASK)
        self.assertEqual(self.screen, "ሰ፳፻፳፮")
        self.assertEqual(self.passed, [IBus.KEY_Control_L])  # only the release; the digits never reach the app

    def test_keypad_digits_and_other_ctrl_keys(self):
        ctrl = IBus.ModifierType.CONTROL_MASK
        self.press(IBus.KEY_KP_7, ctrl)
        self.assertEqual(self.preedit, "፯")
        self.press(IBus.KEY_c, ctrl)  # Ctrl+C still reaches the app
        self.assertEqual(self.screen, "፯")
        self.assertEqual(self.passed, [IBus.KEY_c])
        self.press(IBus.KEY_1, ctrl | IBus.ModifierType.SHIFT_MASK)  # Ctrl+Shift+1 is left alone
        self.assertEqual(self.passed, [IBus.KEY_c, IBus.KEY_1])

    def test_key_release_ignored(self):
        self.press(IBus.KEY_s, IBus.ModifierType.RELEASE_MASK)
        self.assertEqual(self.preedit, "")

    def test_focus_out_leaves_commit_to_daemon(self):
        self.type("Ya")
        # preedit is sent in COMMIT mode, so ibus-daemon commits ያ on focus-out
        self.assertEqual(set(self.modes), {IBus.PreeditFocusMode.COMMIT})
        self.e.do_focus_out()
        self.assertEqual(self.screen, "")  # engine must not commit it a second time
        self.type("se ")
        self.assertEqual(self.screen, "ሰ")  # old ያ is gone from the buffer

    def test_reset_commits_half_typed_letter(self):
        self.type("Ya")
        self.e.do_reset()
        self.assertEqual(self.screen, "ያ")
        self.assertEqual(self.preedit, "")


if __name__ == "__main__":
    unittest.main()
