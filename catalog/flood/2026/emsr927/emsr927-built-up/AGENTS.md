# emsr927-built-up: agent guide

EMSR927, Flood in Nepal (Nepal), activated 2026-08-26. AOIs: 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR927_AOI01_GRA_PRODUCT_v1.zip`, `EMSR927_AOI02_GRA_PRODUCT_v2.zip`, `EMSR927_AOI03_GRA_MONIT01_v1.zip`, `EMSR927_AOI03_GRA_PRODUCT_v1.zip`, `EMSR927_AOI05_GRA_MONIT01_v2.zip`, `EMSR927_AOI05_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `builtUpP` 7,637
- `product_type`: `GRA` 7,637
- `notation`: `Building point` 7,637
- `det_method`: `Photo-interpretation` 7,634; `Not Applicable` 3
- `damage_gra`: `Destroyed` 5,689; `Possibly damaged` 1,232; `Damaged` 716
- `obj_type`: `11-Residential Buildings` 6,088; `995-Unclassified` 969; `12-Non-residential Buildings` 580
- `info`: `997-Not Applicable` 7,057; `127-Other non-residential buildings` 471; `1224-Correctional` 58; `125-Industrial buildings and warehouses` 16; `1263-School, university and research buildings` 11; `123-Wholesale and retail trade buildings` 8; `122-Office buildings` 6; `1251-Industrial buildings` 4; `1272-Buildings used as places of worship and for religious activities` 4; `1221-Institutional` 2
- `dmg_src_name`: `RESURSP` 2,533; `ALOS` 2,343; `Legion` 979; `Pleiades Neo` 596; `PERUSAT` 525; `WorldView-3` 433; `Pleiades-1A-1B` 228
- `or_src_name`: `Overture` 5,005; `Open Street Map` 1,323; `Pleiades Neo` 652; `ESRI World Imagery` 454; `Pleiades-1A-1B` 172; `WorldView-3` 31

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-built-up/emsr927-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR927](../README.md).
- AOI outlines: `aoi_number` joins [emsr927-analysis-extent](../emsr927-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR927' selects these rows.
