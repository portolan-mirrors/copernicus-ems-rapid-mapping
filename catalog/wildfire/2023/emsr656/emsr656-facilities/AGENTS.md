# emsr656-facilities: agent guide

EMSR656, Fire in Castellon and Teruel provinces, Spain (Spain), activated 2023-03-24. AOIs: 01 Villanueva de Viver.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR656_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 62; `facilitiesA` 1
- `product_type`: `GRA` 63
- `notation`: `Not Applicable` 63
- `det_method`: `Photo-interpretation` 63
- `damage_gra`: `Possibly damaged` 63
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 62; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2224-Local electricity and telecommunication cables` 62; `21512-Settling Basin` 1
- `dmg_src_name`: `GeoEye-1` 63
- `or_src_name`: `Open Street Map` 63

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-facilities/emsr656-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR656](../README.md).
- AOI outlines: `aoi_number` joins [emsr656-analysis-extent](../emsr656-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
