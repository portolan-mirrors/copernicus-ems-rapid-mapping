# emsr699-built-up: agent guide

EMSR699, Industrial accident in Osijek, Croatia (Croatia), activated 2023-10-09. AOIs: 01 Brijest.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR699_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 4
- `product_type`: `GRA` 4
- `notation`: `Building footprint` 4
- `det_method`: `Photo-interpretation` 4
- `damage_gra`: `Possibly damaged` 3; `Damaged` 1
- `obj_type`: `12-Non-residential Buildings` 4
- `info`: `125-Industrial buildings and warehouses` 4
- `dmg_src_name`: `Pleiades Neo` 4
- `or_src_name`: `Open Street Map` 2; `ESRI World Imagery` 1; `Pleiades Neo` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/industrial-accident/emsr699/emsr699-built-up/emsr699-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR699](../README.md).
- AOI outlines: `aoi_number` joins [emsr699-analysis-extent](../emsr699-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR699' selects these rows.
