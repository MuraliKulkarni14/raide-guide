# Raid capture (Windows)

Starts capturing by itself when Raid opens, saves a picture of each new menu screen, and zips the pictures when Raid closes.
It never clicks, types or reads the game's memory. It installs nothing. Unzip the folder first, then:

- **Borrowed PC:** double-click **Start Raid Capture.bat** before playing. Minimise it and play as usual.
- **Own PC:** double-click **Start With Windows (own PC only).bat** once. "Stop Starting With Windows.bat" undoes it.

In the game, F9 pauses or resumes and F8 takes one picture (Fn+F9 / Fn+F8 on some laptops).
Zips land in the `captures` folder. If Google Drive for desktop is installed and "My Drive\Raid Recording" exists, they are
copied there too, and Drive uploads them. Otherwise upload the zip to that Drive folder by hand.

It only sees screens you open, so pause about two seconds on the ones that matter. Pictures are taken only while Raid is the
active window; pop-ups on top of the game are captured too. Limits: 600 pictures per game session, zipped every 200.
To remove it, close its window and delete the folder.

Tested 2026-12-31 on four clips of old recordings (800 samples, 83 pictures kept). Not yet run on Windows, and skipping
battles is not tested: no battle footage was available.
