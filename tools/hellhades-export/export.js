(async () => {
  const token = localStorage.getItem("access_token");
  if (location.host !== "raidoptimiser.hellhades.com" || !token) return alert("Open raidoptimiser.hellhades.com and sign in first.");
  const reply = await fetch("/api/Account/v2", { headers: { Authorization: "Bearer " + token, Accept: "application/json" } });
  if (!reply.ok) return alert("HellHades answered " + reply.status + ". Sign in again, or run the extractor first.");
  const all = await reply.json(), keep = {};
  for (const k of ["createdOn", "heroes", "artifacts", "relics", "resources", "shards", "accountStatistics", "arenaPoints", "greatHall", "areaBonuses"]) keep[k] = all[k];
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(keep)], { type: "application/json" }));
  a.download = "raid-account-" + new Date().toISOString().slice(0, 16).replace(/[T:]/g, "-") + ".json";
  a.click();
})();
