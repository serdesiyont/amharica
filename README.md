# Amharica

Type Amharic (ግዕዝ / Ethiopic script) on Linux with a normal Latin keyboard.
Amharica is an [IBus](https://github.com/ibus/ibus) input method: type a consonant, then a vowel key to pick the form.

`selam` → **ሰላም** · `itYoPYa` → **ኢትዮጵያ** · `xamarNa` → **ኣማርኛ**

## Install

Download the package for your distro from the [latest release](https://github.com/serdesiyont/amharica/releases/latest).

| Distro | Command |
| --- | --- |
| Fedora | `sudo dnf install ./amharica-*.noarch.rpm` |
| Debian, Ubuntu, Mint | `sudo apt install ./amharica_*_all.deb` |
| Arch, Manjaro | `sudo pacman -U ./amharica-*-any.pkg.tar.zst` |

Then:

1. Run `ibus restart` (or log out and back in).
2. Open **Settings → Keyboard → Input Sources → +**, search **Amharic**, and pick **Amharica**.
3. Switch between English and Amharica with **Super+Space**.

Amharica needs IBus, the default input system on GNOME. KDE and other desktops work if IBus is the active input method.

## How to type

| You type | Form | Example |
| --- | --- | --- |
| consonant + `e` | 1st | `se` → ሰ |
| consonant + `u` | 2nd | `su` → ሱ |
| consonant + `i` | 3rd | `si` → ሲ |
| consonant + `a` | 4th | `sa` → ሳ |
| consonant + `y` | 5th | `sy` → ሴ |
| consonant alone | 6th | `s` → ስ |
| consonant + `o` | 7th | `so` → ሶ |
| consonant + `ua` | 8th | `sua` → ሷ |

- **`x`** is the አ row: `xe` → አ, `x` → እ. A vowel with no consonant before it types this row too: `i` → ኢ, `a` → ኣ.
- **`y`** only picks the 5th form. **Shift+Y** types the የ row: `Ya` → ያ.
- **Double letters** type the rarer twin rows: `sse` → ሠ, `hhe` → ኀ, `xxe` → ዐ, `zze` → ዠ.
- **`'`** separates letters when you need two in a row: `s's` → ስስ. Type `''` for a real apostrophe.
- The letter you're typing shows underlined until the next key decides it. Backspace edits it first.

### Punctuation

| You type | Result |
| --- | --- |
| `::` | ። |
| `:` | ፡ |
| `,` | ፣ |
| `;` | ፤ |
| `:-` | ፦ |

Digits, `?`, `!`, `.` and brackets stay as they are.

### Ethiopic numerals

Hold **Ctrl**, type the digits, then let go: Ctrl+`2026` → ፳፻፳፮, Ctrl+`100` → ፻.
While Amharica is active these Ctrl+digit shortcuts don't reach apps; switch to English with Super+Space when you need them.

### Full letter chart

| Key | e | u | i | a | y | alone | o | ua |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h` | ሀ | ሁ | ሂ | ሃ | ሄ | ህ | ሆ | — |
| `l` | ለ | ሉ | ሊ | ላ | ሌ | ል | ሎ | ሏ |
| `H` | ሐ | ሑ | ሒ | ሓ | ሔ | ሕ | ሖ | ሗ |
| `m` | መ | ሙ | ሚ | ማ | ሜ | ም | ሞ | ሟ |
| `ss` | ሠ | ሡ | ሢ | ሣ | ሤ | ሥ | ሦ | ሧ |
| `r` | ረ | ሩ | ሪ | ራ | ሬ | ር | ሮ | ሯ |
| `s` | ሰ | ሱ | ሲ | ሳ | ሴ | ስ | ሶ | ሷ |
| `S` | ሸ | ሹ | ሺ | ሻ | ሼ | ሽ | ሾ | ሿ |
| `q` | ቀ | ቁ | ቂ | ቃ | ቄ | ቅ | ቆ | ቋ |
| `b` | በ | ቡ | ቢ | ባ | ቤ | ብ | ቦ | ቧ |
| `v` | ቨ | ቩ | ቪ | ቫ | ቬ | ቭ | ቮ | ቯ |
| `t` | ተ | ቱ | ቲ | ታ | ቴ | ት | ቶ | ቷ |
| `c` | ቸ | ቹ | ቺ | ቻ | ቼ | ች | ቾ | ቿ |
| `hh` | ኀ | ኁ | ኂ | ኃ | ኄ | ኅ | ኆ | ኋ |
| `n` | ነ | ኑ | ኒ | ና | ኔ | ን | ኖ | ኗ |
| `N` | ኘ | ኙ | ኚ | ኛ | ኜ | ኝ | ኞ | ኟ |
| `x` | አ | ኡ | ኢ | ኣ | ኤ | እ | ኦ | ኧ |
| `k` | ከ | ኩ | ኪ | ካ | ኬ | ክ | ኮ | ኳ |
| `K` | ኸ | ኹ | ኺ | ኻ | ኼ | ኽ | ኾ | ዃ |
| `w` | ወ | ዉ | ዊ | ዋ | ዌ | ው | ዎ | — |
| `xx` | ዐ | ዑ | ዒ | ዓ | ዔ | ዕ | ዖ | — |
| `z` | ዘ | ዙ | ዚ | ዛ | ዜ | ዝ | ዞ | ዟ |
| `zz` | ዠ | ዡ | ዢ | ዣ | ዤ | ዥ | ዦ | ዧ |
| `Y` | የ | ዩ | ዪ | ያ | ዬ | ይ | ዮ | — |
| `d` | ደ | ዱ | ዲ | ዳ | ዴ | ድ | ዶ | ዷ |
| `j` | ጀ | ጁ | ጂ | ጃ | ጄ | ጅ | ጆ | ጇ |
| `g` | ገ | ጉ | ጊ | ጋ | ጌ | ግ | ጎ | ጓ |
| `T` | ጠ | ጡ | ጢ | ጣ | ጤ | ጥ | ጦ | ጧ |
| `C` | ጨ | ጩ | ጪ | ጫ | ጬ | ጭ | ጮ | ጯ |
| `P` | ጰ | ጱ | ጲ | ጳ | ጴ | ጵ | ጶ | ጷ |
| `Z` | ፀ | ፁ | ፂ | ፃ | ፄ | ፅ | ፆ | — |
| `ZZ` | ጸ | ጹ | ጺ | ጻ | ጼ | ጽ | ጾ | ጿ |
| `f` | ፈ | ፉ | ፊ | ፋ | ፌ | ፍ | ፎ | ፏ |
| `p` | ፐ | ፑ | ፒ | ፓ | ፔ | ፕ | ፖ | ፗ |

## Build from source

Needs `make`, Python 3, PyGObject and the IBus GObject bindings.

```sh
make test
sudo make install      # installs to /usr/share/amharica and /usr/share/ibus/component
ibus restart
```

Remove it with `sudo make uninstall`. Packagers can use `make install DESTDIR=… PREFIX=/usr VERSION=…`.

| File | What it does |
| --- | --- |
| `mapping.py` | The letter table and the key-sequence logic. No IBus code, so it tests anywhere. |
| `engine.py` | The IBus engine: key events in, Ethiopic text out. |
| `amharica.xml.in` | Registers the engine with IBus. |
| `packaging/` | rpm spec, deb build script and Arch PKGBUILD. |

## Releasing

Push a version tag and GitHub Actions builds the rpm, deb and Arch packages, runs the tests in each, and publishes a release:

```sh
git tag v0.2.0
git push origin v0.2.0
```

The release also carries an AUR-ready `PKGBUILD` with checksums filled in.

## License

[MIT](LICENSE)
