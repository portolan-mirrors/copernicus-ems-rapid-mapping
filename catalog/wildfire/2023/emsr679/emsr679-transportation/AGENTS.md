# emsr679-transportation: agent guide

EMSR679, Wildfire in Thessaly region, Greece (Greece), activated 2023-07-27. AOIs: 01 Agios Georgios Feron.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR679_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 5
- `product_type`: `GRA` 5
- `notation`: `Not Applicable` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Possibly damaged` 5
- `obj_type`: `211-Highways, Streets and Roads` 5
- `info`: `21124-Cart Track` 4; `21122-Local Road` 1
- `dmg_src_name`: `GeoEye-1` 5
- `or_src_name`: `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-transportation/emsr679-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR679](../README.md).
- AOI outlines: `aoi_number` joins [emsr679-analysis-extent](../emsr679-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
