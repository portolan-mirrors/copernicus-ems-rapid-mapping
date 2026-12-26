# emsr721-facilities: agent guide

EMSR721, Flood in Lombardy, Italy (Italy), activated 2024-05-16. AOIs: 01 Gorgonzola.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR721_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 6
- `product_type`: `GRA` 6
- `notation`: `Not Applicable` 6
- `det_method`: `Photo-interpretation` 6
- `damage_gra`: `Possibly damaged` 6
- `obj_type`: `24-Other Civil Engineering Works` 3; `23-Complex Constructions on Industrial Sites` 3
- `info`: `2412-Other sport and recreation constructions` 3; `2301-Constructions for mining or extraction` 3
- `dmg_src_name`: `GeoEye-1` 6
- `or_src_name`: `Open Street Map` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr721/emsr721-facilities/emsr721-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR721](../README.md).
- AOI outlines: `aoi_number` joins [emsr721-analysis-extent](../emsr721-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
