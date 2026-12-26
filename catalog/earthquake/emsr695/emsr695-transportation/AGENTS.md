# emsr695-transportation: agent guide

EMSR695, Earthquake in Marrakesh-Safi Region, Morocco (Morocco), activated 2023-09-09. AOIs: 01 Tamarirt, 02 Amizmiz, 07 Talat-NYaaqoub, 08 Tahnaout.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR695_AOI01_GRA_PRODUCT_v1.zip`, `EMSR695_AOI02_GRA_PRODUCT_v1.zip`, `EMSR695_AOI07_GRA_PRODUCT_v2.zip`, `EMSR695_AOI08_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 17
- `product_type`: `GRA` 17
- `notation`: `Not Applicable` 17
- `det_method`: `Photo-interpretation` 14; `Not Applicable` 3
- `damage_gra`: `Damaged` 14; `Possibly damaged` 3
- `obj_type`: `211-Highways, Streets and Roads` 17
- `info`: `21124-Cart Track` 10; `21122-Local Road` 5; `21120-Primary Road` 2
- `dmg_src_name`: `Pleiades-1A-1B` 10; `Other` 4; `WorldView-3` 3
- `or_src_name`: `Open Street Map` 12; `Pleiades-1A-1B` 3; `ESRI World Imagery` 2

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr695/emsr695-transportation/emsr695-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR695](../README.md).
- AOI outlines: `aoi_number` joins [emsr695-analysis-extent](../emsr695-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
