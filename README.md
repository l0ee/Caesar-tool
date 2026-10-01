# Caesar Cipher Tool v3

An educational Caesar cipher toolkit with a Python terminal interface and a standalone browser interface. Explore substitution ciphers, recover possible plaintexts by trying every non-zero shift, and compare basic cryptography concepts.

For the expanded edition with Vigenère, frequency charts, and index of coincidence, see [Caesar Cipher Tool v4](https://github.com/l0ee/caesar_tool_v4_final).

## Features

- Encrypt and decrypt using Caesar shifts from 1 to 25.
- Try all 25 non-zero shifts and highlight candidates using a simple English-letter score.
- Preserve ASCII letter case, spaces, punctuation, and numbers during Caesar conversion.
- Explore a built-in cipher comparison panel.
- Use either a menu-driven Python program or an HTML/CSS/JavaScript interface.

## Run locally

Requirements: **Python 3**; a modern browser for the web interface. The Python program uses only the standard library.

```bash
git clone https://github.com/l0ee/Caesar-tool.git
cd Caesar-tool
python3 caesarv3.py
```

Choose an operation from the menu and enter the text and shift when prompted. Press `Q` at the main menu to exit.

### Browser interface

From the repository directory:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [http://localhost:8000/home.html](http://localhost:8000/home.html) and launch the tool. The browser interface runs its cipher logic in JavaScript; it does not call the Python script. Its font is loaded from Google Fonts.

## Example

```text
Plaintext:  HELLO WORLD
Shift:      3
Ciphertext: KHOOR ZRUOG
```

Decrypt with the same shift to recover the plaintext, or use brute force to inspect all candidate shifts.

## Learning scope and limitations

- Caesar is a historical cipher, not a way to protect real data: its small keyspace makes exhaustive search straightforward.
- The English score is a heuristic, not a reliable language detector; short messages and non-English text can produce misleading guesses.
- The terminal interface displays MD5 digests; the browser interface displays SHA-256 digests. Hashing is distinct from encryption, and MD5 is not collision-resistant.
- The comparison panel is an introductory reference, not a security assessment. RSA key size is not equivalent to symmetric-key strength, and keyspace alone does not establish security.

## Repository layout

| File | Purpose |
| --- | --- |
| `caesarv3.py` | Python terminal application and cipher functions |
| `home.html` | Browser landing page |
| `index.html` | Browser tool, styling, and JavaScript logic |
