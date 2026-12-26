# emsr922-built-up: agent guide

EMSR922, Wildfire in Montenegro and Bosnia and Herzegovina (Bosnia and Herzegovina, Montenegro), activated 2026-08-15. AOIs: 02 Gjerana, 04 Klopot Momce i Krzanja.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR922_AOI02_GRA_PRODUCT_v1.zip`, `EMSR922_AOI04_GRA_MONIT01_v1.zip`, `EMSR922_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 49
- `product_type`: `GRA` 49
- `notation`: `Building point` 49
- `det_method`: `Not Applicable` 47; `Photo-interpretation` 2
- `damage_gra`: `Possibly damaged` 48; `Damaged` 1
- `obj_type`: `995-Unclassified` 49
- `info`: `997-Not Applicable` 49
- `dmg_src_name`: `Legion` 49
- `or_src_name`: `Open Street Map` 49

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-built-up/emsr922-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR922](../README.md).
- AOI outlines: `aoi_number` joins [emsr922-analysis-extent](../emsr922-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR922' selects these rows.
