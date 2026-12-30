# My Techō

A small personal tracker for health, habits, streaks, money and travel. It is one web page that installs on your phone and works offline.

<img src="docs/mytecho.gif" width="380" alt="A new user opens mytecho.netlify.app in Safari, adds My Techō to the Home Screen and opens it. They add 40 trainer sessions and mark one, start a streak, count stretch breaks, tick a new habit, save and restore a backup, then turn on Money and Travel to log the trainer payment and a trip.">

*Everything shown is sample data. Safari, the Home Screen and the Files screens are simplified drawings, so yours will look a little different.*

## What it does

- **Health:** steps, sleep, weight, water, workouts and energy, with charts. Log them yourself, or let Apple Health fill most of them in, including what Garmin or Fitbit writes there.
- **Habits:** daily ticks, and some can tick themselves, such as "10k steps or a workout".
- **Counters:** count anything you do more than once a day, with an optional target.
- **Streaks:** days since you gave something up, with milestones. One tap if you slip.
- **Sessions:** a set number that counts down to 0, such as 40 paid trainer sessions, or up to a goal with a reward. One tap starts the next round.
- **Money and travel:** income, expense and investment, with savings as the rest. Trips with the places you visited.

## Where your data lives

On your device. You can save a backup file whenever you like, for example to iCloud Drive or Google Drive. If you turn on Google Drive sync, your data is also in your own Drive, through a short script that you deploy yourself. There is no My Techō server and no account. The page loads its font from Google Fonts and its chart library from jsDelivr.

## Set it up

1. **Put it online:** fork this repo and turn on GitHub Pages.
2. **Install it:**
   - **iPhone:** open your address in Safari, then Share > Add to Home Screen.
   - **Android:** open your address in Chrome, then the ⋮ menu > Add to Home screen (or Install app).

That's all it needs. My Techō starts with habits only, and you can turn on Health, Money and Travel in Settings. Two extras are off too, under Advanced settings:

- **Google Drive:** keeps your devices in step.
- **Apple Health:** fills in your steps, sleep, weight and workouts. It needs Google Drive.

**[SETUP.md](SETUP.md) has every step.**

Apple Health needs an iPhone. Everything else works in any modern browser.

## Good to know

- With Apple Health on, steps arrive once a day is over, so you see yesterday's total and not a live count.
- Importing workouts from Apple Health needs the free Actions app, because Shortcuts can't read workouts by itself.
- Amounts are in Indian rupees, with other currencies converted.
- This is an early version. If a step doesn't work for you, please open an issue.

## Licence

[MIT](LICENSE). Use it, change it and share it.
