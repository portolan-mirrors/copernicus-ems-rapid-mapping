# emsr777-facilities: agent guide

EMSR777, Tropical Storm Sara in Belize (Belize), activated 2024-11-15. AOIs: 02 San Ignacio.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR777_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 5
- `product_type`: `GRA` 5
- `notation`: `Not Applicable` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Possibly damaged` 5
- `obj_type`: `23-Complex Constructions on Industrial Sites` 3; `24-Other Civil Engineering Works` 2
- `info`: `2301-Constructions for mining or extraction` 3; `2412-Other sport and recreation constructions` 2
- `dmg_src_name`: `GeoEye-1` 5
- `or_src_name`: `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-facilities/emsr777-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR777](../README.md).
- AOI outlines: `aoi_number` joins [emsr777-analysis-extent](../emsr777-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
