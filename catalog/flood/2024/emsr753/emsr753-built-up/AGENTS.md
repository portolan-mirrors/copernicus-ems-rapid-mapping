# emsr753-built-up: agent guide

EMSR753, Flood in Borno, Nigeria (Nigeria), activated 2024-09-10. AOIs: 01 Maiduguri.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR753_AOI01_GRA_MONIT01_v1.zip`, `EMSR753_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpA` 2,417
- `product_type`: `GRA` 2,417
- `notation`: `Building block` 2,417
- `det_method`: `Photo-interpretation` 2,417
- `damage_gra`: `Possibly damaged` 2,411; `Damaged` 6
- `obj_type`: `11-Residential Buildings` 2,402; `12-Non-residential Buildings` 15
- `info`: `997-Not Applicable` 2,402; `123-Wholesale and retail trade buildings` 6; `1264-Hospital or institutional care buildings` 6; `1263-School, university and research buildings` 3
- `dmg_src_name`: `GeoEye-1` 1,230; `Pleiades-1A-1B` 1,187
- `or_src_name`: `Open Street Map` 2,357; `Pleiades-1A-1B` 60

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-built-up/emsr753-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR753](../README.md).
- AOI outlines: `aoi_number` joins [emsr753-analysis-extent](../emsr753-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR753' selects these rows.
