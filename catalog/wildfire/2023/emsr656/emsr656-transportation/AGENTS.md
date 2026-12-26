# emsr656-transportation: agent guide

EMSR656, Fire in Castellon and Teruel provinces, Spain (Spain), activated 2023-03-24. AOIs: 01 Villanueva de Viver.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR656_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 36
- `product_type`: `GRA` 36
- `notation`: `Not Applicable` 36
- `det_method`: `Photo-interpretation` 36
- `damage_gra`: `Possibly damaged` 36
- `obj_type`: `211-Highways, Streets and Roads` 36
- `info`: `21124-Cart Track` 23; `21122-Local Road` 13
- `dmg_src_name`: `GeoEye-1` 36
- `or_src_name`: `Open Street Map` 36

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-transportation/emsr656-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR656](../README.md).
- AOI outlines: `aoi_number` joins [emsr656-analysis-extent](../emsr656-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
