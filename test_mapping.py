import unittest

from mapping import ROWS, TABLE, Composer, ethiopic_number, sequences, type_text


class TableTest(unittest.TestCase):
    def test_row_count_and_size(self):
        self.assertEqual(len(ROWS), 34)
        self.assertEqual(len(sequences()), 267)

    def test_orders(self):
        for keys, letter in {"se": "ሰ", "su": "ሱ", "si": "ሲ", "sa": "ሳ", "sy": "ሴ",
                             "s": "ስ", "so": "ሶ", "sua": "ሷ"}.items():
            self.assertEqual(TABLE[keys], letter, keys)

    def test_x_and_y(self):
        self.assertEqual(TABLE["x"], "እ")
        self.assertEqual(TABLE["xe"], "አ")
        self.assertEqual(TABLE["xa"], "ኣ")
        self.assertEqual(TABLE["Ye"], "የ")
        self.assertEqual(TABLE["Y"], "ይ")

    def test_bare_vowels_are_the_x_row(self):
        for v in ("e", "u", "i", "a", "y", "o", "ua"):
            self.assertEqual(TABLE[v], TABLE["x" + v], v)
        self.assertEqual(TABLE["y"], "ኤ")
        self.assertEqual(TABLE["ua"], "ኧ")

    def test_rare_letters(self):
        for keys, letter in {"sse": "ሠ", "hhe": "ኀ", "xxe": "ዐ", "zze": "ዠ",
                             "Ze": "ፀ", "ZZe": "ጸ", "ss": "ሥ", "Z": "ፅ"}.items():
            self.assertEqual(TABLE[keys], letter, keys)

    def test_labialized_wa(self):
        self.assertEqual(TABLE["qua"], "ቋ")
        self.assertEqual(TABLE["kua"], "ኳ")
        self.assertEqual(TABLE["gua"], "ጓ")
        self.assertEqual(TABLE["hhua"], "ኋ")
        for key in ("h", "w", "xx", "Y", "Z"):
            self.assertNotIn(key + "ua", TABLE)

    def test_all_letters_are_ethiopic(self):
        for keys, letter in sequences().items():
            self.assertTrue(0x1200 <= ord(letter) <= 0x137F, keys)


class NumberTest(unittest.TestCase):
    def test_numbers(self):
        for n, want in {1: "፩", 9: "፱", 10: "፲", 11: "፲፩", 25: "፳፭", 99: "፺፱", 100: "፻",
                        101: "፻፩", 200: "፪፻", 1000: "፲፻", 1100: "፲፩፻", 2026: "፳፻፳፮",
                        10000: "፼", 10100: "፼፻", 12345: "፼፳፫፻፵፭", 100000: "፲፼",
                        1000000: "፻፼", 1010000: "፻፩፼", 100000000: "፼፼", 0: "0"}.items():
            self.assertEqual(ethiopic_number(n), want, n)

    def test_composer_digits(self):
        c = Composer()
        c.feed("s")
        self.assertEqual(c.feed_digit("2"), "ስ")  # a numeral finishes the pending letter
        self.assertEqual(c.feed_digit("5"), "")
        self.assertEqual(c.preedit, "፳፭")
        self.assertTrue(c.backspace())
        self.assertEqual(c.preedit, "፪")
        self.assertEqual(c.feed("s"), ("፪", True))  # a letter finishes the numeral
        self.assertEqual(c.flush(), "ስ")


class TypingTest(unittest.TestCase):
    def test_every_sequence_types_its_letter(self):
        for keys, letter in TABLE.items():
            self.assertEqual(type_text(keys), letter, keys)

    def test_words(self):
        self.assertEqual(type_text("selam"), "ሰላም")
        self.assertEqual(type_text("xitYoPYa"), "ኢትዮጵያ")
        self.assertEqual(type_text("xamarNa"), "ኣማርኛ")
        self.assertEqual(type_text("selam leqal"), "ሰላም ለቃል")

    def test_double_tap_and_separator(self):
        self.assertEqual(type_text("sse"), "ሠ")
        self.assertEqual(type_text("s'se"), "ስሰ")
        self.assertEqual(type_text("s's"), "ስስ")
        self.assertEqual(type_text("sss"), "ሥስ")
        self.assertEqual(type_text("''"), "'")
        self.assertEqual(type_text("n'e"), "ንአ")

    def test_vowel_after_vowel_starts_x_row(self):
        self.assertEqual(type_text("hua"), "ሁኣ")  # ሁ has no wa form
        self.assertEqual(type_text("suxa"), "ሱኣ")
        self.assertEqual(type_text("sea"), "ሰኣ")
        self.assertEqual(type_text("itYoPYa"), "ኢትዮጵያ")  # bare i, no x needed
        self.assertEqual(type_text("ua"), "ኧ")

    def test_punctuation(self):
        self.assertEqual(type_text("selam::"), "ሰላም።")
        self.assertEqual(type_text("s,"), "ስ፣")
        self.assertEqual(type_text(";"), "፤")
        self.assertEqual(type_text(":-"), "፦")
        self.assertEqual(type_text("s:s"), "ስ፡ስ")

    def test_untouched_keys_pass_through(self):
        self.assertEqual(type_text("se 2025?"), "ሰ 2025?")

    def test_preedit_and_backspace(self):
        c = Composer()
        c.feed("s")
        self.assertEqual(c.preedit, "ስ")
        c.feed("u")
        self.assertEqual(c.preedit, "ሱ")
        self.assertTrue(c.backspace())
        self.assertEqual(c.preedit, "ስ")
        self.assertTrue(c.backspace())
        self.assertEqual(c.preedit, "")
        self.assertFalse(c.backspace())

    def test_feed_commits_previous_letter(self):
        c = Composer()
        c.feed("s")
        self.assertEqual(c.feed("e"), ("", True))
        self.assertEqual(c.feed("l"), ("ሰ", True))
        self.assertEqual(c.feed(" "), ("ል", False))
        self.assertEqual(c.buf, "")


if __name__ == "__main__":
    unittest.main()
