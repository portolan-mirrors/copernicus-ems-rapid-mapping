# emsr679-built-up: agent guide

EMSR679, Wildfire in Thessaly region, Greece (Greece), activated 2023-07-27. AOIs: 01 Agios Georgios Feron.

Layers `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR679_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpA` 299
- `product_type`: `GRA` 299
- `notation`: `Building block` 299
- `det_method`: `Photo-interpretation` 299
- `damage_gra`: `Possibly damaged` 278; `Damaged` 18; `Destroyed` 3
- `obj_type`: `12-Non-residential Buildings` 220; `11-Residential Buildings` 79
- `info`: `1271-Non-residential farm buildings` 164; `997-Not Applicable` 79; `1251-Industrial buildings` 44; `1279-Military` 12
- `dmg_src_name`: `GeoEye-1` 299
- `or_src_name`: `ESRI World Imagery` 239; `Open Street Map` 60

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-built-up/emsr679-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR679](../README.md).
- AOI outlines: `aoi_number` joins [emsr679-analysis-extent](../emsr679-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR679' selects these rows.
