# emsr839-crisis-information: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 07 Bamba Kot, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI07_GRA_MONIT01_v2.zip`, `EMSR839_AOI09_GRA_PRODUCT_v1.zip`, `EMSR839_AOI10_GRA_MONIT01_v1.zip`, `EMSR839_AOI10_GRA_PRODUCT_v1.zip`, `EMSR839_AOI11_GRA_PRODUCT_v1.zip`, `EMSR839_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 1,846
- `product_type`: `GRA` 1,846
- `obj_desc`: `Temporary camp` 1,846
- `notation`: `Not Applicable` 1,846
- `det_method`: `Photo-interpretation` 1,846
- `obj_type`: `Camp` 1,846
- `dmg_src_name`: `WorldView-2` 1,000; `WorldView-3` 669; `Legion` 105; `Pleiades Neo` 72
- `or_src_name`: `WorldView-2` 1,000; `WorldView-3` 669; `Legion` 105; `Pleiades Neo` 72

`obj_desc` = `Temporary camp` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-crisis-information/emsr839-crisis-information.parquet')
WHERE "obj_desc" = 'Temporary camp'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
