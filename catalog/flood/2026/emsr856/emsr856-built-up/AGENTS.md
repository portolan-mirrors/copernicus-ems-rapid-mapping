# emsr856-built-up: agent guide

EMSR856, Flood in  Albania and Montenegro (Albania, Montenegro), activated 2026-01-09. AOIs: 03 Balldren, 04 Fusje-Mamurrass, 06 Bishan, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR856_AOI03_GRA_PRODUCT_v1.zip`, `EMSR856_AOI04_GRA_PRODUCT_v1.zip`, `EMSR856_AOI06_GRA_PRODUCT_v1.zip`, `EMSR856_AOI09_GRA_PRODUCT_v1.zip`, `EMSR856_AOI10_GRA_PRODUCT_v1.zip`, `EMSR856_AOI11_GRA_PRODUCT_v1.zip`, `EMSR856_AOI12_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 2,153
- `product_type`: `GRA` 2,153
- `notation`: `Building point` 2,153
- `det_method`: `Photo-interpretation` 1,920; `Not Applicable` 233
- `damage_gra`: `Possibly damaged` 2,022; `Damaged` 131
- `obj_type`: `11-Residential Buildings` 1,046; `995-Unclassified` 996; `12-Non-residential Buildings` 111
- `info`: `997-Not Applicable` 2,042; `127-Other non-residential buildings` 79; `1274-Other buildings not elsewhere classified` 23; `123-Wholesale and retail trade buildings` 5; `1211-Hotel buildings` 2; `1271-Non-residential farm buildings` 1; `1272-Buildings used as places of worship and for religious activities` 1
- `dmg_src_name`: `WorldView-2` 1,638; `Pleiades-1A-1B` 280; `Legion` 235
- `or_src_name`: `Open Street Map` 1,685; `Pleiades-1A-1B` 199; `WorldView-2` 169; `ESRI World Imagery` 100

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-built-up/emsr856-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR856](../README.md).
- AOI outlines: `aoi_number` joins [emsr856-analysis-extent](../emsr856-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR856' selects these rows.
