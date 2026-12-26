# emsr780-built-up: agent guide

EMSR780, Tropical Cyclone CHIDO in Mayotte, France (France), activated 2024-12-13. AOIs: 02 Koungou, 03 Kaweni, 04 Mamoudzou, 05 La Vigie, 06 Majicavo-Koropa, 07 Bandrele, 08 Dembeni.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR780_AOI02_GRA_PRODUCT_v1.zip`, `EMSR780_AOI03_GRA_PRODUCT_v1.zip`, `EMSR780_AOI04_GRA_PRODUCT_v1.zip`, `EMSR780_AOI05_GRA_PRODUCT_v1.zip`, `EMSR780_AOI06_GRA_PRODUCT_v1.zip`, `EMSR780_AOI07_GRA_PRODUCT_v1.zip`, `EMSR780_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 25,400
- `product_type`: `GRA` 25,400
- `notation`: `Building point` 25,400
- `det_method`: `Photo-interpretation` 25,374; `Not Applicable` 26
- `damage_gra`: `Destroyed` 10,878; `Damaged` 9,144; `Possibly damaged` 5,378
- `obj_type`: `995-Unclassified` 17,438; `11-Residential Buildings` 7,322; `12-Non-residential Buildings` 640
- `info`: `997-Not Applicable` 24,760; `127-Other non-residential buildings` 269; `123-Wholesale and retail trade buildings` 99; `1263-School, university and research buildings` 82; `122-Office buildings` 68; `1274-Other buildings not elsewhere classified` 54; `1251-Industrial buildings` 18; `1264-Hospital or institutional care buildings` 14; `1272-Buildings used as places of worship and for religious activities` 11; `1211-Hotel buildings` 9; `1271-Non-residential farm buildings` 4; `1241-Communication buildings, stations, terminals and associated buildings` 4; `1223-Fire station` 2; `1221-Institutional` 2; `1262-Museums and libraries` 1; `1222-Police station` 1; `1220-Administrative` 1; `1252-Reservoirs, silos and warehouses` 1
- `dmg_src_name`: `Pleiades-1A-1B` 19,102; `Pleiades Neo` 6,298
- `or_src_name`: `Open Street Map` 23,732; `Pleiades-1A-1B` 1,027; `Pleiades Neo` 267; `ESRI World Imagery` 213; `GeoEye-1` 161

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-built-up/emsr780-built-up.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR780](../README.md).
- AOI outlines: `aoi_number` joins [emsr780-analysis-extent](../emsr780-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR780' selects these rows.
