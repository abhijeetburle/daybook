# Setting up Daybook

| File | What it is |
|---|---|
| `app/` | The app. `index.html` is all of it; the other four files make it installable and work offline. |
| `Code.gs` | The script that reads and writes your Google Drive. |
| `shortcuts/` | Two iPhone shortcuts for Apple Health, and the script that built them. |

You can open `app/index.html` on your Mac right now. The steps below add your phone, Drive and Apple Health.

## 1. Put the app online (needed for the iPhone)

An iPhone only installs web apps from an `https://` address. Any static host works, such as Netlify Drop, Cloudflare Pages or GitHub Pages.

**Upload only the `app` folder.** It has no personal data in it. Don't upload the whole project: `samples/` holds a card statement.

On the iPhone, open the address in Safari, then Share, **Add to Home Screen**. Always use that icon: the installed app and Safari keep separate data. Use the same address on your Mac.

When the app changes, upload the `app` folder to the same address again. Your data stays on your devices.

## 2. Google Drive

1. Go to script.google.com and create a project.
2. Replace everything in the editor with `Code.gs`. Change `KEY` to a long passphrase of your own.
3. **Deploy > New deployment > Web app**. Execute as **Me**, access **Anyone**. Approve Drive access.
4. In Daybook, open Settings and paste the Web App URL and your key. Tap **Push to Drive**.
5. Do the same on your other device, and turn on **Sync by itself** on both.

"Anyone" is needed so the phone can reach the script. Your key keeps other people out, so make it long and don't share it. If you edit the script later, use **Manage deployments > Edit > New version**, so the URL stays the same.

Push merges what is already in Drive first, so one device can't wipe out the other's entries.

## 3. Apple Health

Do step 2 first: the shortcuts save to your Drive, and Daybook picks the data up when you open it.

**Get your watch's data into Apple Health**

- **Garmin:** in Garmin Connect, open Settings > Connected Apps > Apple Health and turn everything on.
- **Fitbit:** in the Google Health app (the renamed Fitbit app), open Connections > Apps and services > Apple Health. This arrived in August 2026. Reports disagree on whether it includes weight, so check yours.

**Add the shortcuts**

The `shortcuts` folder should hold `Daybook Health.shortcut` and `Daybook Workouts.shortcut` (Finder may hide the `.shortcut` ending). If either is missing, open Terminal on your Mac, go to the project folder and run this to create both again:

```bash
python3 shortcuts/build_shortcuts.py
```

It needs macOS and an internet connection, because Apple signs the files. It prints "Signed" for each one.

1. AirDrop `shortcuts/Daybook Health.shortcut` to the iPhone and open it. Paste the Web App URL and key when asked.
2. For workouts, first install the free **Actions** app by Sindre Sorhus, because Shortcuts can't read workouts by itself. Then add `Daybook Workouts.shortcut` the same way.
3. Open iPhone Settings, find Shortcuts, then Advanced, and turn on **Allow Sharing Large Amounts of Data**.
4. Run each shortcut once by hand, with the phone unlocked, and allow what it asks for.

**Make it automatic**

In Shortcuts, open Automation and create one: **App > Garmin Connect** (or Google Health) **> Is Closed > Run Immediately**. Add a **Run Shortcut** action for Daybook Health, then another for Daybook Workouts.

Avoid the Time of Day trigger. iOS locks Health data while the phone is locked, so it often sends nothing.

**How the numbers work**

- **Steps** are saved for finished days only. Your phone and watch both count, so Daybook uses whichever counted more that day and never adds them together.
- **Sleep** counts towards the day you woke up. Time awake is left out.
- Each run looks back over several days, so a missed day usually fills itself in.
- Anything you typed in yourself is never replaced.

**If it doesn't work**

- **"No health samples found":** Apple Health has none of that kind. If you never record weight, delete the Weight part at the end of the shortcut.
- **"Daybook didn't save your health data":** the URL or key in the shortcut is wrong.
- **Shortcut worked but nothing shows:** open Settings in Daybook and tap **Check for health data**.
