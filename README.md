# amharic-x

Amharic input method for IBus. Type a consonant, then a vowel key:

| Keys | Order | Example |
| --- | --- | --- |
| consonant + `e` | 1st | `se` → ሰ |
| consonant + `u` | 2nd | `su` → ሱ |
| consonant + `i` | 3rd | `si` → ሲ |
| consonant + `a` | 4th | `sa` → ሳ |
| consonant + `y` | 5th | `sy` → ሴ |
| consonant alone | 6th | `s` → ስ |
| consonant + `o` | 7th | `so` → ሶ |
| consonant + `ua` | 8th | `sua` → ሷ |

`x` is the አ row (`xe` → አ), and a vowel with no consonant before it types that row too
(`i` → ኢ, `a` → ኣ). `Y` is the የ row, and `'` separates letters (`s's` → ስስ).

Punctuation: `::` → ።, `:` → ፡, `,` → ፣, `;` → ፤, `:-` → ፦.

Numerals: hold Ctrl and type the digits; the number is written when you let go of Ctrl
(Ctrl+2 0 2 6 → ፳፻፳፮). These Ctrl+digit shortcuts no longer reach apps while Amharic (x) is on.

The full table lives in `mapping.py`.

## Install

Needs `ibus` and `python3-gobject` (preinstalled on Fedora and Ubuntu desktops).

```sh
make test
sudo make install
ibus restart
```

Then Settings → Keyboard → Input Sources → + → Amharic → **Amharic (x)**. Switch layouts with Super+Space.

Uninstall: `sudo make uninstall && ibus restart`.

Packagers: `make install DESTDIR=… PREFIX=/usr`.
