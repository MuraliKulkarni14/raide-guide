# Raid capture (Windows)

Saves a picture of the Raid window each time the screen changes and settles, then zips them.
It never clicks, types or reads the game's memory. It installs nothing and uploads nothing.

1. Unzip the folder anywhere and double-click **Start Raid Capture.bat**.
2. In the game press **F9** (Fn+F9 on some laptops). Pause about two seconds on each screen. Press F9 again to finish.
   **F8** takes one picture.
3. Put the zip it shows you into the Google Drive folder **Raid Recording** and say "new capture".

Pictures are taken only while Raid is the active window. Pop-ups on top of the game are captured too.
To remove it, delete the folder.

Quick tour (after changes): the champions that changed, on the gear, relic and mastery tabs; Faction Wars map; shards; arena.
Full tour (about monthly): the whole collection.

Reading it: `python3 pipeline/account_sync.py ZIP`. Tested 2026-12-31: the picture picker on 1,059 frames of an old
recording (235 kept). Not yet run on Windows.
