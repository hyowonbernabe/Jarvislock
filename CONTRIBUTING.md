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

Everything in [`assets/`](assets) is original, except the small pictures in `assets/game/`, which belong to Valve and are only for `docs/best-builds.html`. Do not add Valve's logo, art, fonts or hero portraits anywhere else. The SVG files have their letters turned into shapes because GitHub does not load fonts inside images. Each picture has a light and a dark version, so change both.

By contributing you agree that your work is shared under the [MIT licence](LICENSE).
