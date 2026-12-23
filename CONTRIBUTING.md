# Contributing

Thanks for helping. The most useful thing you can do is report advice that is wrong or out of date.

## Report a problem

[Open an issue](https://github.com/hyowonbernabe/JarvisLock/issues/new/choose) with what you asked, what the coach said, and what it should have said. A link to patch notes or a screenshot of the item in the shop settles most questions.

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

The tools use Python's standard library only. Please keep it that way. Anything that reads game memory, plays for the user or shows information a spectator could not see will not be accepted.

## Change the pictures

Everything in [`assets/`](assets) is original. Do not add Valve's logo, art, fonts or hero portraits. The SVG files have their letters turned into shapes because GitHub does not load fonts inside images. Each picture has a light and a dark version, so change both.

By contributing you agree that your work is shared under the [MIT licence](LICENSE).
