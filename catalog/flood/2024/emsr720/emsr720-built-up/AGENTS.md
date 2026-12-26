# emsr720-built-up: agent guide

EMSR720, Flood in Rio Grande Do Sul State, Brazil (Brazil), activated 2024-05-03. AOIs: 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR720_AOI01_GRA_MONIT01_v1.zip`, `EMSR720_AOI01_GRA_PRODUCT_v1.zip`, `EMSR720_AOI02_GRA_PRODUCT_v1.zip`, `EMSR720_AOI03_GRA_PRODUCT_v1.zip`, `EMSR720_AOI04_GRA_MONIT01_v1.zip`, `EMSR720_AOI04_GRA_PRODUCT_v1.zip`, `EMSR720_AOI05_GRA_MONIT01_v3.zip`, `EMSR720_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 3,361
- `product_type`: `GRA` 3,361
- `notation`: `Building point` 3,361
- `det_method`: `Photo-interpretation` 3,361
- `damage_gra`: `Possibly damaged` 2,331; `Destroyed` 649; `Damaged` 381
- `obj_type`: `995-Unclassified` 1,782; `11-Residential Buildings` 1,510; `12-Non-residential Buildings` 69
- `info`: `997-Not Applicable` 3,315; `127-Other non-residential buildings` 20; `1251-Industrial buildings` 13; `1263-School, university and research buildings` 4; `1271-Non-residential farm buildings` 3; `1280-Cemetery` 2; `123-Wholesale and retail trade buildings` 1; `1272-Buildings used as places of worship and for religious activities` 1; `1221-Institutional` 1; `1241-Communication buildings, stations, terminals and associated buildings` 1
- `dmg_src_name`: `Pleiades Neo` 2,676; `WorldView-3` 423; `GeoEye-1` 262
- `or_src_name`: `Open Street Map` 2,331; `ESRI World Imagery` 994; `Pleiades Neo` 36

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-built-up/emsr720-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR720](../README.md).
- AOI outlines: `aoi_number` joins [emsr720-analysis-extent](../emsr720-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR720' selects these rows.
