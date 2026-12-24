# Contributing

Thanks for helping. The most useful thing you can do is report advice that is wrong or out of date.

## Report a problem

[Open an issue](https://github.com/hyowonbernabe/Jarvislock/issues/new/choose) with what you asked, what the coach said, and what it should have said. A link to patch notes or a screenshot of the item in the shop settles most questions.

## Fix a page yourself

1. Read [`knowledge/GUIDE.md`](knowledge/GUIDE.md). It says which sources to trust and how pages are laid out.
2. Change the file. Say where each fact comes from, and mark opinion as opinion.
3. Run the checker from the main folder. It needs Python 3 and nothing else:

   ```bash
   python tools/check.py
   ```

4. Send a pull request (a proposed change on GitHub) and say which patch you checked against.

A few rules that save time:

- **No facts from memory**, yours or an AI's. The game changes every month.
- **Do not edit `data/` by hand.** [`tools/refresh.py`](tools/refresh.py) writes it, so your change would be lost.
- **Use your own words.** Do not paste guides or patch notes.
- **Keep personal things out:** no account names, emails or paths from your computer. Your own profile in `knowledge/me/` is ignored by Git on purpose.

## Change the code

The tools use Python's standard library only. Please keep it that way. The one key in `.claude/skills/jarvislock/` may use what its first lines list, and nothing more. Anything that reads game memory, plays for the user or shows information a spectator could not see will not be accepted.

## Push to main

Everything on `main` is live, so it has to say how current it is. Run `python tools/stamp.py` first. It checks Valve's news for patch notes we have not covered yet, then writes the "Last updated" line in `README.md` and `CLAUDE.md`. GitHub fails the push check when that line is old.

## Change the pictures

The pictures in the README are in [`assets/readme/`](assets/readme), each in a wide and a phone version, made from [`source.html`](assets/readme/source.html) next to them. Letters are part of the picture because GitHub does not load fonts inside images, so write the same words in the `alt` text.

The coach, the street and the posters are our own drawings. The small pictures of heroes, items and abilities belong to Valve: they may show what the text is about, and the README has to say whose they are. Do not add Valve's logo or font files, and nothing that could make this look like an official page.

By contributing you agree that your work is shared under the [MIT licence](LICENSE).
