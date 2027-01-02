# LG Channels Playlists

Channel counts are from the live LG API (Jan 2027).

## Multi-region (`lgchannelsepgmaker.py`)

Generated into `LG_Channels_EPG_output/` with:

```bash
python lgchannelsepgmaker.py --all --combined --skip-drm
```

**All regions:** `all.m3u` — 5,824 channels (5,794 with `--skip-drm`) — EPG: `all.xml.gz`
Channels in `all.m3u` are grouped by region, labeled with the full country name.

| Region | Playlist | Channels |
|---|---|---|
| Argentina | `LG_Channels_AR.m3u` | 160 |
| Australia | `LG_Channels_AU.m3u` | 176 |
| Austria | `LG_Channels_AT.m3u` | 194 |
| Belgium | `LG_Channels_BE.m3u` | 84 |
| Brazil | `LG_Channels_BR.m3u` | 229 |
| Canada | `LG_Channels_CA.m3u` | 244 |
| Chile | `LG_Channels_CL.m3u` | 159 |
| Colombia | `LG_Channels_CO.m3u` | 160 |
| Denmark | `LG_Channels_DK.m3u` | 221 |
| Finland | `LG_Channels_FI.m3u` | 187 |
| France | `LG_Channels_FR.m3u` | 210 |
| Germany | `LG_Channels_DE.m3u` | 242 |
| India | `LG_Channels_IN.m3u` | 206 |
| Ireland | `LG_Channels_IE.m3u` | 168 |
| Italy | `LG_Channels_IT.m3u` | 208 |
| Japan | `LG_Channels_JP.m3u` | 20 |
| Luxembourg | `LG_Channels_LU.m3u` | 76 |
| Mexico | `LG_Channels_MX.m3u` | 224 |
| Netherlands | `LG_Channels_NL.m3u` | 202 |
| New Zealand | `LG_Channels_NZ.m3u` | 122 |
| Norway | `LG_Channels_NO.m3u` | 222 |
| Peru | `LG_Channels_PE.m3u` | 160 |
| Poland | `LG_Channels_PL.m3u` | 62 |
| Portugal | `LG_Channels_PT.m3u` | 75 |
| Singapore | `LG_Channels_SG.m3u` | 64 |
| South Korea | `LG_Channels_KR.m3u` | 101 |
| Spain | `LG_Channels_ES.m3u` | 225 |
| Sweden | `LG_Channels_SE.m3u` | 224 |
| Switzerland | `LG_Channels_CH.m3u` | 203 |
| Taiwan | `LG_Channels_TW.m3u` | 83 |
| United Arab Emirates | `LG_Channels_AE.m3u` | 91 |
| United Kingdom | `LG_Channels_GB.m3u` | 357 |
| USA | `LG_Channels_US.m3u` | 465 (435 with `--skip-drm`) |

Each `LG_Channels_<CC>.m3u` has a matching EPG file `LG_Channels_<CC>.xml` in the same folder.

## US only (`lg_gen.py`)

Uses the US web API (`api.lgchannels.com`); cannot fetch other regions.

```bash
python lg_gen.py
```

| Region | Playlist | EPG | Channels |
|---|---|---|---|
| USA | `lg_channels_us.m3u` | `lg_channels_us.xml` | 207 |
