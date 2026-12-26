# emsr781-built-up: agent guide

EMSR781, Tropical Cyclone CHIDO in Mozambique (Mozambique), activated 2024-12-15. AOIs: 03 Metuge, 04 Mieze, 05 Mecufi, 06 Chiure, 07 Namapa, 08 Lurio, 09 Odinepa.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR781_AOI03_GRA_PRODUCT_v1.zip`, `EMSR781_AOI04_GRA_PRODUCT_v1.zip`, `EMSR781_AOI05_GRA_PRODUCT_v2.zip`, `EMSR781_AOI06_GRA_PRODUCT_v1.zip`, `EMSR781_AOI07_GRA_PRODUCT_v1.zip`, `EMSR781_AOI08_GRA_PRODUCT_v1.zip`, `EMSR781_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 31,054
- `product_type`: `GRA` 31,054
- `notation`: `Building point` 31,054
- `det_method`: `Photo-interpretation` 31,054
- `damage_gra`: `Destroyed` 20,940; `Possibly damaged` 6,278; `Damaged` 3,836
- `obj_type`: `11-Residential Buildings` 26,641; `995-Unclassified` 4,128; `12-Non-residential Buildings` 285
- `info`: `997-Not Applicable` 30,769; `127-Other non-residential buildings` 178; `1263-School, university and research buildings` 63; `1280-Cemetery` 17; `1264-Hospital or institutional care buildings` 13; `1220-Administrative` 10; `1271-Non-residential farm buildings` 2; `1221-Institutional` 1; `1241-Communication buildings, stations, terminals and associated buildings` 1
- `dmg_src_name`: `GeoEye-1` 12,698; `Pleiades Neo` 8,766; `WorldView-2` 7,983; `Pleiades-1A-1B` 1,188; `WorldView-3` 419
- `or_src_name`: `WorldView-3` 9,209; `GeoEye-1` 8,864; `ESRI World Imagery` 8,808; `Open Street Map` 3,766; `Overture Maps` 400; `Pleiades-1A-1B` 7

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-built-up/emsr781-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR781](../README.md).
- AOI outlines: `aoi_number` joins [emsr781-analysis-extent](../emsr781-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR781' selects these rows.
