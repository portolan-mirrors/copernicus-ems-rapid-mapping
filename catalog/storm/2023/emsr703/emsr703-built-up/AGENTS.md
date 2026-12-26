# emsr703-built-up: agent guide

EMSR703, Tropical cyclone OTIS-23 in Acapulco, Mexico (Mexico), activated 2023-10-26. AOIs: 01 Acapulco Coast, 02 Acapulco Inland.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR703_AOI01_GRA_MONIT01_v2.zip`, `EMSR703_AOI01_GRA_PRODUCT_v1.zip`, `EMSR703_AOI02_GRA_MONIT01_v2.zip`, `EMSR703_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 15,720
- `product_type`: `GRA` 15,720
- `notation`: `Building block` 15,720
- `det_method`: `Photo-interpretation` 15,720
- `damage_gra`: `Damaged` 12,276; `Destroyed` 2,509; `Possibly damaged` 935
- `obj_type`: `11-Residential Buildings` 15,262; `12-Non-residential Buildings` 458
- `info`: `997-Not Applicable` 15,264; `127-Other non-residential buildings` 410; `126-Public entertainment, education, hospital or institutional care buildings` 18; `125-Industrial buildings and warehouses` 12; `1263-School, university and research buildings` 10; `1274-Other buildings not elsewhere classified` 4; `1251-Industrial buildings` 2
- `dmg_src_name`: `Pleiades Neo` 11,350; `<null>` 4,111; `WorldView-3` 259
- `or_src_name`: `ESRI World Imagery` 15,478; `Open Street Map` 121; `<null>` 121

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-built-up/emsr703-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR703](../README.md).
- AOI outlines: `aoi_number` joins [emsr703-analysis-extent](../emsr703-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR703' selects these rows.
