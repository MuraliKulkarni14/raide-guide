# HellHades export

The HellHades extractor reads the account from the running game and uploads it to raidoptimiser.hellhades.com.
This bookmark then saves that account data as one file. No menu walking.

**Risk:** the extractor is a third-party tool. Plarium doesn't endorse any and says some can lead to restrictions.
Pick the *no-Helper* download: it leaves out the part that acts inside the game. Use it on your own PC only.

1. Make a bookmark in the browser and paste the line below as its address.
2. Open Raid, run the extractor, wait until the site shows the new data.
3. On raidoptimiser.hellhades.com, signed in, click the bookmark. `raid-account-….json` downloads.
4. Attach the file in the chat, or put it in the Drive folder "Raid Recording".

```
javascript:(async () => { const token = localStorage.getItem("access_token"); if (location.host !== "raidoptimiser.hellhades.com" || !token) return alert("Open raidoptimiser.hellhades.com and sign in first."); const reply = await fetch("/api/Account/v2", { headers: { Authorization: "Bearer " + token, Accept: "application/json" } }); if (!reply.ok) return alert("HellHades answered " + reply.status + ". Sign in again, or run the extractor first."); const all = await reply.json(), keep = {}; for (const k of ["createdOn", "heroes", "artifacts", "relics", "resources", "shards", "accountStatistics", "arenaPoints", "greatHall", "areaBonuses"]) keep[k] = all[k]; const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(keep)], { type: "application/json" })); a.download = "raid-account-" + new Date().toISOString().slice(0, 16).replace(/[T:]/g, "-") + ".json"; a.click(); })();
```

The bookmark sends nothing anywhere. It asks HellHades for your own account and leaves out your user id, name and
clan. `export.js` is the readable version. Import: `python3 pipeline/change_report.py raid-account-….json`.
