# emsr679-facilities: agent guide

EMSR679, Wildfire in Thessaly region, Greece (Greece), activated 2023-07-27. AOIs: 01 Agios Georgios Feron.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR679_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 8
- `product_type`: `GRA` 8
- `notation`: `Not Applicable` 8
- `det_method`: `Photo-interpretation` 8
- `damage_gra`: `Possibly damaged` 7; `Destroyed` 1
- `obj_type`: `23-Complex Constructions on Industrial Sites` 7; `24-Other Civil Engineering Works` 1
- `info`: `2302-Power plant constructions` 7; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `GeoEye-1` 8
- `or_src_name`: `Open Street Map` 8

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-facilities/emsr679-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR679](../README.md).
- AOI outlines: `aoi_number` joins [emsr679-analysis-extent](../emsr679-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
