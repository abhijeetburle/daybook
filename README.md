# Daybook

A small personal tracker for health, habits, streaks, money and travel. It is one web page that installs on your phone and works offline.

<img src="docs/daybook.gif" width="420" alt="Daybook filling in yesterday's steps, sleep, weight and workout, then ticking habits and growing a streak. All numbers are sample data.">

*Everything shown is sample data.*

## What it does

- **Apple Health:** two iPhone Shortcuts send your recent steps, sleep, weight and workouts from Apple Health, including what Garmin or Fitbit writes there.
- **Habits:** daily ticks, and some can tick themselves, such as "10k steps or a workout".
- **Counters:** count anything you do more than once a day, with an optional target.
- **Streaks:** days since you gave something up, with milestones. One tap if you slip.
- **Sessions:** a set number that counts down to 0, such as 40 paid trainer sessions, or up to a goal with a reward. One tap starts the next round.
- **Money and travel:** income, expense and investment, with savings as the rest. Trips with the places you visited.

## Where your data lives

In your browser. If you turn on sync, it is also in your own Google Drive, through a short script that you deploy yourself. There is no Daybook server and no account. The page loads its font from Google Fonts and its chart library from jsDelivr.

## Set it up

1. **Put it online:** fork this repo and turn on GitHub Pages.
2. **Install it:** open your address in Safari, then Share > Add to Home Screen.
3. **Connect Google Drive:** paste `Code.gs` and `appsscript.json` into Google Apps Script, with a passphrase of your own. The script can only open files it created.
4. **Connect Apple Health:** add the two Shortcuts from `shortcuts/`.

**[SETUP.md](SETUP.md) has every step.** You can stop after step 2 and log things by hand.

Apple Health needs an iPhone. Everything else works in any modern browser.

## Good to know

- Steps arrive once a day is over, so you see yesterday's total and not a live count.
- Importing workouts needs the free Actions app, because Shortcuts can't read workouts by itself.
- Amounts are in Indian rupees, with other currencies converted.
- This is an early version. If a step doesn't work for you, please open an issue.

## Licence

[MIT](LICENSE). Use it, change it and share it.
