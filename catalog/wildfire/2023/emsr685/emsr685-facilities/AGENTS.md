# emsr685-facilities: agent guide

EMSR685, Fire in Tenerife, Spain (Spain), activated 2023-08-16. AOIs: 01 Candelaria.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR685_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 16; `facilitiesA` 2
- `product_type`: `GRA` 18
- `notation`: `Not Applicable` 18
- `det_method`: `Photo-interpretation` 18
- `damage_gra`: `Possibly damaged` 18
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 16; `24-Other Civil Engineering Works` 2
- `info`: `2214-Long-distance electricity lines` 15; `2412-Other sport and recreation constructions` 2; `221-Long-distance pipelines, communication and electricity lines` 1
- `dmg_src_name`: `GeoEye-1` 17; `WorldView-3` 1
- `or_src_name`: `Open Street Map` 18

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-facilities/emsr685-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR685](../README.md).
- AOI outlines: `aoi_number` joins [emsr685-analysis-extent](../emsr685-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
