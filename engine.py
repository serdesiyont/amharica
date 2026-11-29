"""IBus engine for the am-x Amharic layout. Started by ibus-daemon via amharic-x.xml."""
import gi

gi.require_version("IBus", "1.0")
from gi.repository import GLib, GObject, IBus  # noqa: E402

from mapping import Composer  # noqa: E402

BUS_NAME = "org.freedesktop.IBus.AmharicX"
SHORTCUT_MODS = (IBus.ModifierType.CONTROL_MASK | IBus.ModifierType.MOD1_MASK
                 | IBus.ModifierType.SUPER_MASK)
MODS = SHORTCUT_MODS | IBus.ModifierType.SHIFT_MASK
CTRL_KEYS = (IBus.KEY_Control_L, IBus.KEY_Control_R)
# top-row and keypad digits -> "0".."9"
DIGITS = {getattr(IBus, f"KEY_{p}{d}"): str(d) for p in ("", "KP_") for d in range(10)}


class AmharicXEngine(IBus.Engine):
    __gtype_name__ = "AmharicXEngine"

    @property
    def composer(self):
        # ponytail: lazy, because IBus.Factory builds engines from C and skips Python __init__ args
        if not hasattr(self, "_composer"):
            self._composer = Composer()
        return self._composer

    def do_process_key_event(self, keyval, keycode, state):
        c = self.composer
        if state & IBus.ModifierType.RELEASE_MASK:
            if keyval in CTRL_KEYS and c.num:  # one Ctrl hold = one numeral
                self._finish()
            return False
        if state & MODS == IBus.ModifierType.CONTROL_MASK and keyval in DIGITS:
            self._commit(c.feed_digit(DIGITS[keyval]))
            self._show()
            return True
        if state & SHORTCUT_MODS:  # Ctrl/Alt/Super shortcuts: finish the letter, let the app have the key
            self._finish()
            return False
        if keyval == IBus.KEY_BackSpace and c.backspace():
            self._show()
            return True
        ch = IBus.keyval_to_unicode(keyval)
        if not ch or not ch.isprintable():  # Enter, Tab, arrows, ...
            self._finish()
            return False
        commit, handled = c.feed(ch)
        self._commit(commit)
        self._show()
        return handled

    def _commit(self, text):
        if text:
            self.commit_text(IBus.Text.new_from_string(text))

    def _finish(self):
        """Commit the half-typed letter as it stands."""
        self._commit(self.composer.flush())
        self._show()

    def _show(self):
        text = self.composer.preedit
        if not text:
            self.hide_preedit_text()
            return
        t = IBus.Text.new_from_string(text)
        t.append_attribute(IBus.AttrType.UNDERLINE, IBus.AttrUnderline.SINGLE, 0, len(text))
        # COMMIT mode: on focus-out ibus-daemon commits this preedit itself
        self.update_preedit_text_with_mode(t, len(text), True, IBus.PreeditFocusMode.COMMIT)

    # never drop a half-typed letter when focus moves or the app resets the input
    def do_focus_out(self):
        # the daemon already committed the preedit (COMMIT mode); commit_text here would be dropped
        self.composer.flush()

    def do_reset(self):
        self._finish()

    def do_disable(self):
        self._finish()


def main():
    IBus.init()
    bus = IBus.Bus()
    if not bus.is_connected():
        raise SystemExit("amharic-x: cannot connect to ibus-daemon")
    bus.connect("disconnected", lambda *_: loop.quit())
    factory = IBus.Factory.new(bus.get_connection())
    factory.add_engine("amharic-x", GObject.type_from_name("AmharicXEngine"))
    bus.request_name(BUS_NAME, 0)
    loop = GLib.MainLoop()
    loop.run()


if __name__ == "__main__":
    main()
