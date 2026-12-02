"""Amharica layout: the letter table and the key-sequence composer. No IBus imports, so it tests anywhere."""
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


LETTERS = sequences()
# a vowel with no consonant before it types the አ family, same as x + vowel
BARE_VOWELS = {v: LETTERS["x" + v] for v in ("e", "u", "i", "a", "y", "o", "ua")}
TABLE = LETTERS | BARE_VOWELS | PUNCT

ONES = " ፩፪፫፬፭፮፯፰፱"
TENS = " ፲፳፴፵፶፷፸፹፺"


def ethiopic_number(n):
    """Integer -> Ethiopic numeral. Digits pair up right to left; pairs are joined by ፻ (x100) and ፼ (x10000)."""
    if n == 0:
        return "0"  # ponytail: Ethiopic has no zero; ASCII 0 is the usual stand-in
    s = str(n)
    s = "0" * (len(s) % 2) + s
    pairs = [int(s[i:i + 2]) for i in range(0, len(s), 2)]
    out = ""
    for i, val in enumerate(pairs):
        pos = len(pairs) - 1 - i  # 0 = last pair
        if val == 0:
            if pos % 2 == 0 and pos > 0 and out:
                out += "፼"  # ፼ still marks its place: 1,000,000 = ፻፼
            continue
        # ፩ is dropped before ፻, and before ፼ when nothing comes first: 100 = ፻, 10000 = ፼
        if val == 1 and pos > 0 and (pos % 2 == 1 or not out):
            digits = ""
        else:
            digits = TENS[val // 10].strip() + ONES[val % 10].strip()
        out += digits + ("" if pos == 0 else "፻" if pos % 2 else "፼")
    return out
PREFIXES = {seq[:i] for seq in TABLE for i in range(1, len(seq) + 1)}
# every prefix is itself a complete sequence, so the pending buffer always has an output
assert PREFIXES <= TABLE.keys()


class Composer:
    """Turns keystrokes into Ethiopic text.

    `buf` holds the keys of the letter still being typed; `num` the digits of a numeral being typed.
    """

    def __init__(self):
        self.buf = ""
        self.num = ""

    @property
    def preedit(self):
        if self.num:
            return ethiopic_number(int(self.num))
        return TABLE[self.buf] if self.buf else ""

    def feed_digit(self, d):
        """Add a digit to the numeral being typed. Returns any letter it finished."""
        out = "" if self.num else self.flush()
        self.num += d
        return out

    def feed(self, ch):
        """Feed one character. Returns (text to commit, whether the key was consumed)."""
        if not self.num and self.buf + ch in PREFIXES:
            self.buf += ch
            return "", True
        out = self.flush()
        if ch in PREFIXES:
            self.buf = ch
            return out, True
        return out, False  # not ours: the caller lets the key through after committing `out`

    def flush(self):
        out, self.buf, self.num = self.preedit, "", ""
        return out

    def backspace(self):
        """Drop the last pending key or digit. Returns False when nothing was pending."""
        if self.num:
            self.num = self.num[:-1]
        elif self.buf:
            self.buf = self.buf[:-1]
        else:
            return False
        return True


def type_text(keys):
    """Type a whole key string and return what ends up on screen (passed-through keys included)."""
    c, out = Composer(), []
    for ch in keys:
        commit, handled = c.feed(ch)
        out.append(commit if handled else commit + ch)
    return "".join(out) + c.flush()
