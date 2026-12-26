# emsr695-crisis-information: agent guide

EMSR695, Earthquake in Marrakesh-Safi Region, Morocco (Morocco), activated 2023-09-09. AOIs: 02 Amizmiz, 03 Asni, 07 Talat-NYaaqoub, 08 Tahnaout.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR695_AOI02_GRA_PRODUCT_v1.zip`, `EMSR695_AOI03_GRA_PRODUCT_v4.zip`, `EMSR695_AOI07_GRA_PRODUCT_v2.zip`, `EMSR695_AOI08_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 70
- `product_type`: `GRA` 70
- `obj_desc`: `Temporary camp` 67; `Blocked road / interruption` 3
- `notation`: `Not Applicable` 70
- `det_method`: `Photo-interpretation` 70
- `obj_type`: `Camp` 67; `Physical Barrier` 3
- `dmg_src_name`: `WorldView-3` 56; `Other` 9; `Pleiades-1A-1B` 5
- `or_src_name`: `WorldView-3` 53; `Other` 9; `Pleiades-1A-1B` 5; `Not Applicable` 3

`obj_desc` = `Temporary camp` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr695/emsr695-crisis-information/emsr695-crisis-information.parquet')
WHERE "obj_desc" = 'Temporary camp'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR695](../README.md).
- AOI outlines: `aoi_number` joins [emsr695-analysis-extent](../emsr695-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
