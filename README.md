# LG Channels Playlists

This repo runs two different scripts:

- `lgchannelsepgmaker.py` — pulls all **33 regions** (per-region playlists + a combined `all.m3u`)
- `lg_gen.py` — pulls the **US only** playlist from the US web API
- All playlists auto load the (EPG) with the .m3u 

Channel counts are from the live LG API (Jan 2027). Some channels are **geo-blocked** to their region (mostly Pluto TV-hosted streams and some regional channels) and only play from a matching-region connection. 39 channels are **DRM-protected** (Widevine/DASH) and will not play in normal IPTV players; counts in parentheses show the total after `--skip-drm`.

## Multi-region (`lgchannelsepgmaker.py`)

Generated into `LG_Channels_EPG_output/` with:

```bash
python lgchannelsepgmaker.py --all --combined --skip-drm
```

Channels in `all.m3u` are grouped by region, labeled with the full country name.

| Region | Channels | Playlist URL |
|---|---|---|
| All regions | 5,824 (5,785 with `--skip-drm`) | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/all.m3u |
| Argentina | 160 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_AR.m3u |
| Australia | 176 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_AU.m3u |
| Austria | 194 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_AT.m3u |
| Belgium | 84 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_BE.m3u |
| Brazil | 229 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_BR.m3u |
| Canada | 244 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_CA.m3u |
| Chile | 159 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_CL.m3u |
| Colombia | 160 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_CO.m3u |
| Denmark | 221 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_DK.m3u |
| Finland | 187 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_FI.m3u |
| France | 210 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_FR.m3u |
| Germany | 242 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_DE.m3u |
| India | 206 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_IN.m3u |
| Ireland | 168 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_IE.m3u |
| Italy | 208 (204 with `--skip-drm`) | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_IT.m3u |
| Japan | 20 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_JP.m3u |
| Luxembourg | 76 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_LU.m3u |
| Mexico | 224 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_MX.m3u |
| Netherlands | 202 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_NL.m3u |
| New Zealand | 122 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_NZ.m3u |
| Norway | 222 (221 with `--skip-drm`) | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_NO.m3u |
| Peru | 160 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_PE.m3u |
| Poland | 62 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_PL.m3u |
| Portugal | 75 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_PT.m3u |
| Singapore | 64 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_SG.m3u |
| South Korea | 101 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_KR.m3u |
| Spain | 225 (221 with `--skip-drm`) | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_ES.m3u |
| Sweden | 224 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_SE.m3u |
| Switzerland | 203 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_CH.m3u |
| Taiwan | 83 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_TW.m3u |
| United Arab Emirates | 91 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_AE.m3u |
| United Kingdom | 357 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_GB.m3u |
| USA | 465 (435 with `--skip-drm`) | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/LG_Channels_US.m3u |

Each region has a matching EPG at the same URL with `.xml` instead of `.m3u`; the combined playlist's EPG is https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/LG_Channels_EPG_output/all.xml.gz

## US only (`lg_gen.py`)

Uses the US web API (`api.lgchannels.com`); cannot fetch other regions.

```bash
python lg_gen.py
```

| Region | Channels | Playlist URL | EPG URL |
|---|---|---|---|
| USA | 207 | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/lg_channels_us.m3u | https://raw.githubusercontent.com/BuddyChewChew/lg-playlist-generator/main/lg_channels_us.xml |
