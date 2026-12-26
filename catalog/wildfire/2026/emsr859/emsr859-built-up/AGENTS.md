# emsr859-built-up: agent guide

EMSR859, Wildfires in the Biobio and Nuble Regions, Chile (Chile), activated 2026-01-21. AOIs: 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR859_AOI01_GRA_PRODUCT_v3.zip`, `EMSR859_AOI02_GRA_PRODUCT_v3.zip`, `EMSR859_AOI03_GRA_PRODUCT_v1.zip`, `EMSR859_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 7,676
- `product_type`: `GRA` 7,676
- `notation`: `Building point` 7,676
- `det_method`: `Photo-interpretation` 7,676
- `damage_gra`: `Possibly damaged` 7,676
- `obj_type`: `11-Residential Buildings` 7,671; `12-Non-residential Buildings` 5
- `info`: `997-Not Applicable` 7,671; `127-Other non-residential buildings` 5
- `dmg_src_name`: `SPOT-6-7` 6,787; `Pleiades-1A-1B` 806; `PlanetScope` 83
- `or_src_name`: `Open Street Map` 7,571; `Sentinel-2` 83; `ESRI World Imagery` 22

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-built-up/emsr859-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR859](../README.md).
- AOI outlines: `aoi_number` joins [emsr859-analysis-extent](../emsr859-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR859' selects these rows.
