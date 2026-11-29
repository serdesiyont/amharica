"""am-x layout: the letter table and the key-sequence composer. No IBus imports, so it tests anywhere."""
import unicodedata

# key sequence -> first-order letter of the row
ROWS = {
    "h": 0x1200, "l": 0x1208, "H": 0x1210, "m": 0x1218, "ss": 0x1220, "r": 0x1228,
    "s": 0x1230, "S": 0x1238, "q": 0x1240, "b": 0x1260, "v": 0x1268, "t": 0x1270,
    "c": 0x1278, "hh": 0x1280, "n": 0x1290, "N": 0x1298, "x": 0x12A0, "k": 0x12A8,
    "K": 0x12B8, "w": 0x12C8, "xx": 0x12D0, "z": 0x12D8, "zz": 0x12E0, "Y": 0x12E8,
    "d": 0x12F0, "j": 0x1300, "g": 0x1308, "T": 0x1320, "C": 0x1328, "P": 0x1330,
    "Z": 0x1340, "ZZ": 0x1338, "f": 0x1348, "p": 0x1350,
}
# vowel suffix -> offset from the row base; "" = bare key = 6th order
ORDERS = {"e": 0, "u": 1, "i": 2, "a": 3, "y": 4, "": 5, "o": 6}
# "'" alone is a separator that types nothing; "''" types a real apostrophe
PUNCT = {"::": "።", ":": "፡", ",": "፣", ";": "፤", ":-": "፦", "'": "", "''": "'"}


def wa(base):
    """8th order (Cwa): base+7 when Unicode names it *WA, else the labialized row's wa (base+11)."""
    for cp, suffix in ((base + 7, "WA"), (base + 11, "WAA")):
        try:
            if unicodedata.name(chr(cp)).endswith(suffix):
                return chr(cp)
        except ValueError:
            pass
    return None


def sequences():
    """Every letter key sequence -> output letter."""
    out = {}
    for key, base in ROWS.items():
        for v, off in ORDERS.items():
            out[key + v] = chr(base + off)
        if (w := wa(base)):
            out[key + "ua"] = w
    return out


TABLE = sequences() | PUNCT
PREFIXES = {seq[:i] for seq in TABLE for i in range(1, len(seq) + 1)}
# every prefix is itself a complete sequence, so the pending buffer always has an output
assert PREFIXES <= TABLE.keys()


class Composer:
    """Turns keystrokes into Ethiopic text. `buf` holds the keys of the letter still being typed."""

    def __init__(self):
        self.buf = ""

    @property
    def preedit(self):
        return TABLE[self.buf] if self.buf else ""

    def feed(self, ch):
        """Feed one character. Returns (text to commit, whether the key was consumed)."""
        if self.buf + ch in PREFIXES:
            self.buf += ch
            return "", True
        out = self.flush()
        if ch in PREFIXES:
            self.buf = ch
            return out, True
        return out, False  # not ours: the caller lets the key through after committing `out`

    def flush(self):
        out, self.buf = self.preedit, ""
        return out

    def backspace(self):
        """Drop the last pending key. Returns False when nothing was pending."""
        if not self.buf:
            return False
        self.buf = self.buf[:-1]
        return True


def type_text(keys):
    """Type a whole key string and return what ends up on screen (passed-through keys included)."""
    c, out = Composer(), []
    for ch in keys:
        commit, handled = c.feed(ch)
        out.append(commit if handled else commit + ch)
    return "".join(out) + c.flush()
