# Setting up My Techō

**Only step 1 is needed.** After it, My Techō works by itself and keeps everything on your device, with no account.

| Step | Do you need it? |
|---|---|
| 1. Put it on your phone | Yes |
| 2. Save a backup | Recommended, nothing to set up |
| 3. Google Drive sync | Only to keep two devices in step |
| 4. Apple Health | iPhone only, to have steps, sleep, weight and workouts filled in for you |

Steps 3 and 4 are off until you turn them on, in Settings under **Advanced settings**.

To look around first, download the repo and open `app/index.html` on your computer.

## 1. Put it on your phone

Phones only install web apps from an `https://` address. GitHub Pages is free and needs nothing installed:

1. Fork this repo.
2. In your fork, open **Settings > Pages**. Under Branch, choose `main` and `/ (root)`, then **Save**.
3. After a minute or two your copy is at `https://YOUR-NAME.github.io/daybook/app/`.

Any other static host works too, such as Netlify Drop or Cloudflare Pages. There, upload just the `app` folder.

What you log is saved in your browser, not in these files, so your copy of the site holds none of your data. **Never commit backups, statements or your Google Drive `KEY` to a public fork.**

**iPhone:** open the address in Safari, then Share, **Add to Home Screen**. Always use that icon: the installed app and Safari keep separate data, and Safari can clear a website's data if you don't open it for a week.

**Android:** open the address in Chrome, then the **⋮** menu, **Add to Home screen** (or **Install app**). The app shares its data with Chrome, so clearing Chrome's site data clears it too.

That's the whole setup. My Techō starts with habits only. To add the Health, Money or Travel tab, turn it on in Settings.

To get a newer version, use **Sync fork** on GitHub, or upload the `app` folder to the same address again. Then close My Techō and open it again while online, twice if it still looks the same. Your data and your tabs stay as they were.

## 2. Save a backup

Your data is only on your device, so save a copy now and then:

1. In My Techō, open Settings and tap **Save Backup**.
2. On an iPhone, choose **Save to Files**, then **iCloud Drive**. On Android or a computer, the file goes to your downloads. On Android, copy it to Google Drive from there, so you still have it if you lose the phone.

To bring it back, or to move to another device, tap **Restore Backup** and pick the file.

This isn't automatic, because a web app can't write to iCloud by itself. For automatic sync, use Google Drive.

## 3. Google Drive (optional)

First, in My Techō, open Settings, then **Advanced settings**, and turn on **Google Drive**. The two files to copy are there too.

1. Go to script.google.com and create a project.
2. Replace everything in the editor with `Code.gs`. Change `KEY` to a long passphrase of your own, there in the editor and not in your fork.
3. Open **Project Settings** and turn on **Show "appsscript.json" manifest file in editor**. Back in the editor, open `appsscript.json` and replace everything in it with the one from this repo. Save both files.
4. **Deploy > New deployment > Web app**. Execute as **Me**, access **Anyone**. Approve the permissions.
5. In My Techō, go back to **Advanced settings** and paste the Web App URL and your key. Tap **Push to Drive**.
6. On your other device, turn on **Google Drive** the same way and paste the same URL and key. Then turn on **Sync automatically** on both.

"Anyone" is needed so the phone can reach the script. Your key keeps other people out, so make it long and don't share it. If you edit the script later, use **Manage deployments > Edit > New version**, so the URL stays the same.

Push merges what is already in Drive first, so one device can't wipe out the other's entries.

**What the script can reach**

- Google asks you to approve two things: files the script itself creates, and connecting to an outside service. It needs the second to read its own files back, and `appsscript.json` limits it to Google Drive's address.
- It can't open anything else in your Drive. Don't skip the `appsscript.json` step: that file is what sets the limit.
- Your data is in two files in My Drive, `dashboard_backup.json` and `dashboard_health.json`. You can move them to a folder, but don't rename them.

**If you set this up before 24 December 2026:** replace both files, then use **Manage deployments > Edit > New version** and approve the new permissions. Then push from each device. If Google doesn't let the script see the old files, it starts new ones.

## 4. Apple Health (optional, iPhone only)

On Android, log your health numbers in the Health tab yourself.

Do step 3 first, then turn on **Apple Health** under **Advanced settings**. It needs Google Drive: the shortcuts save to your Drive, and My Techō picks the data up when you open it.

**Get your watch's data into Apple Health**

- **Garmin:** in Garmin Connect, open Settings > Connected Apps > Apple Health and turn everything on.
- **Fitbit:** in the Google Health app (the renamed Fitbit app), open Connections > Apps and services > Apple Health. This arrived in August 2026. Reports disagree on whether it includes weight, so check yours.

**Add the shortcuts**

The shortcuts still carry the app's earlier name, Daybook. The `shortcuts` folder should hold `Daybook Health.shortcut` and `Daybook Workouts.shortcut` (Finder may hide the `.shortcut` ending). If either is missing, open Terminal on your Mac, go to the project folder and run this to create both again:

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

- **Steps** are saved for finished days only. Your phone and watch both count, so My Techō uses whichever counted more that day and never adds them together.
- **Sleep** counts towards the day you woke up. Time awake is left out.
- Each run looks back over several days, so a missed day usually fills itself in.
- Anything you typed in yourself is never replaced.

**If it doesn't work**

- **"No health samples found":** Apple Health has none of that kind. If you never record weight, delete the Weight part at the end of the shortcut.
- **"Daybook didn't save your health data":** the URL or key in the shortcut is wrong.
- **Shortcut worked but nothing shows:** in My Techō, open Settings, then **Advanced settings**, and tap **Check for health data**.

## What the files are

| File | What it is |
|---|---|
| `app/` | The app. `index.html` is all of it; the other four files make it installable and work offline. |
| `Code.gs` | The script that saves your data to your Google Drive. |
| `appsscript.json` | The script's permissions. It limits the script to files it created itself. |
| `shortcuts/` | Two iPhone shortcuts for Apple Health, and the script that built them. |
