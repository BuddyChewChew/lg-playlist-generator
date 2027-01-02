# Multiple LG Channels regions (playlist + EPG)

Based on https://github.com/BuddyChewChew/lg-playlist-generator

## What the repo actually has

| Script | Regions | Output | Data source |
|---|---|---|---|
| `lg_gen.py` | US only (hardcoded) | `lg_channels_us.m3u` + `.xml` | `api.lgchannels.com/api/v1.0/schedulelist` |
| `lgchannelsepgmaker.py` | 33 regions (`--countries`, `--all`) | `LG_Channels_XX.xml` per region (+ combined `all.xml.gz` in workflow) | `*.tv.wiselg.com` (LG TV auth + schedules API) |

Why `lg_gen.py` can't just be pointed at another country: its API is US-only.
Sending `x-device-country: GB` / `DE` / `CA` / `AU` returns
`HTTP 500 {"code":"1301","message":"getScheduleList : Failed to get category and schedule"}`.
The maintained successor repo (`BuddyChewChew/fast-channels`, `lg/generate.py`) uses
the same US-only API.

`lgchannelsepgmaker.py` already fetches 33 regions, and the same wiselg API response
*does* include a playable `mediaStaticUrl` for every channel (US/GB/DE/CA/JP/BR/PL
all verified, ~100% of channels have one, plus `logoImg`, genre and schedule).
The original script simply dropped those fields and only wrote XMLTV.

## What changed in `lgchannelsepgmaker.py` (this folder)

- Keeps `mediaStaticUrl`, `logoImg`, genre category and `drmFlag` in `normalize()`.
- Expands `[DEVICE_ID]`, `[UA]`, `[COUNTRY]`, `[NONCE]`, etc. macros in stream URLs
  (same approach as `fast-channels/lg/generate.py`); unknown macros become empty.
- Writes `LG_Channels_<CC>.m3u` next to `LG_Channels_<CC>.xml` for every region.
  M3U `tvg-id` matches the XMLTV channel id, so each region is self-contained.
- `--combined` writes `all.m3u`, `all.xml` and `all.xml.gz` for all selected
  regions in one go. `all.m3u` lists channels grouped by region (sorted by full
  country name, with `group-title` set to the full country name, e.g.
  "United Kingdom", "Germany", "USA") rather than by genre. Channel ids get a
  `<CC>-` prefix so the merged EPG has no collisions (US and CA share 29 channel
  ids, and GB ids already end in `_GB`).
- `--skip-drm` drops `drmFlag=true` channels (30 in US), which ordinary IPTV
  players cannot play.
- `--epg-base-url` (or automatic `GITHUB_REPOSITORY`/`GITHUB_REF_NAME` detection
  in Actions) fills the M3U `x-tvg-url` attribute.

## Usage

```bash
# Just a few regions -> per-region .m3u + .xml
python lgchannelsepgmaker.py --countries DE GB FR CA

# All 33 regions -> per-region files + one merged playlist/EPG
python lgchannelsepgmaker.py --all --combined --skip-drm

# See available region codes
python lgchannelsepgmaker.py --list-countries
```

Outputs in `LG_Channels_EPG_output/`:

```
LG_Channels_DE.m3u / LG_Channels_DE.xml
LG_Channels_GB.m3u / LG_Channels_GB.xml
...
all.m3u / all.xml / all.xml.gz        (with --combined)
```

Updated GitHub Actions workflow is in `.github/workflows/lg-epg.yml`: it runs
`--all --combined --skip-drm`, the old separate "combine XML" step is removed
(it would overwrite the prefixed `all.xml.gz`), and all `*.m3u`/`all.*` files are
committed.

## Caveats

- Streams are geo-blocked by the broadcaster/CDN. A DE URL from a US IP usually
  returns 403; use a matching-region connection. Playlists are generated fine
  regardless.
- DRM channels (`drmFlag=true`) need Widevine and will not play in VLC/Kodi/etc.
  Use `--skip-drm` if you don't want dead entries.
- The `x-tvg-url` in generated M3Us only points at GitHub raw files if you run in
  Actions (or pass `--epg-base-url https://raw.githubusercontent.com/<you>/<repo>/<branch>/LG_Channels_EPG_output`).
  Locally the header is plain `#EXTM3U`; point your player at `LG_Channels_XX.xml`
  / `all.xml.gz` manually.
- Not run locally (no Python on this machine); logic was verified against live
  API responses for US/GB/DE/CA/JP/BR/PL and all 33 regions' channel counts.
