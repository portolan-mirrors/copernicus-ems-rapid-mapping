# emsr927-facilities: agent guide

EMSR927, Flood in Nepal (Nepal), activated 2026-08-26. AOIs: 01 Syapru Besi, 02 Timure, 03 Bidur.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR927_AOI01_GRA_PRODUCT_v1.zip`, `EMSR927_AOI02_GRA_PRODUCT_v2.zip`, `EMSR927_AOI03_GRA_MONIT01_v1.zip`, `EMSR927_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 23; `facilitiesL` 8
- `product_type`: `GRA` 31
- `notation`: `Not Applicable` 31
- `det_method`: `Photo-interpretation` 31
- `damage_gra`: `Destroyed` 27; `Possibly damaged` 4
- `obj_type`: `23-Complex Constructions on Industrial Sites` 20; `215-Harbours, waterways, dams and other waterworks` 7; `24-Other Civil Engineering Works` 2; `22-Pipelines, Communication and Electricity Lines` 2
- `info`: `23022-Power plant constructions Solar` 10; `2152-Dams` 7; `23020-Power plant constructions  Hydro-electric` 6; `23027-Power Substation` 2; `2304-Heavy industrial plants, not elsewhere classified` 2; `2421-Aquaculture` 2; `223-Aqueducts, irrigation and cultivation waterworks` 2
- `dmg_src_name`: `ALOS` 14; `PERUSAT` 8; `RESURSP` 7; `Legion` 1; `WorldView-3` 1
- `or_src_name`: `ESRI World Imagery` 23; `Open Street Map` 6; `Pleiades Neo` 2

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-facilities/emsr927-facilities.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR927](../README.md).
- AOI outlines: `aoi_number` joins [emsr927-analysis-extent](../emsr927-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
