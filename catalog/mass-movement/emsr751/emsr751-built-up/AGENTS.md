# emsr751-built-up: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_GRA_PRODUCT_v1.zip`, `EMSR751_AOI01_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 1,564
- `product_type`: `REF` 1,542; `GRA` 22
- `notation`: `Building point` 1,564
- `det_method`: `Photo-interpretation` 1,564
- `damage_gra`: `<null>` 1,542; `Possibly damaged` 20; `Damaged` 2
- `obj_type`: `995-Unclassified` 1,026; `11-Residential Buildings` 523; `12-Non-residential Buildings` 15
- `info`: `997-Not Applicable` 1,549; `127-Other non-residential buildings` 5; `1274-Other buildings not elsewhere classified` 4; `1280-Cemetery` 2; `1263-School, university and research buildings` 2; `1221-Institutional` 1; `123-Wholesale and retail trade buildings` 1
- `dmg_src_name`: `Not Applicable` 1,542; `Pleiades-1A-1B` 22
- `or_src_name`: `Open Street Map` 919; `Pleiades Neo` 633; `WorldView-3` 12

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-built-up/emsr751-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- AOI outlines: `aoi_number` joins [emsr751-analysis-extent](../emsr751-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR751' selects these rows.
