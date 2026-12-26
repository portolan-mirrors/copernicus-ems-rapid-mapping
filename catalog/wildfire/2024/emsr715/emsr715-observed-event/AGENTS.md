# emsr715-observed-event: agent guide

EMSR715, Wildfire in Valparaiso region, Chile (Chile), activated 2024-02-04. AOIs: 01 Valparaiso, 02 Santa Cruz, 03 Malalcahuello.

Layers `observedEventA`, `previousObservedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR715_AOI01_DEL_PRODUCT_v2.zip`, `EMSR715_AOI01_FEP_PRODUCT_v1.zip`, `EMSR715_AOI01_GRA_PRODUCT_v3.zip`, `EMSR715_AOI02_DEL_PRODUCT_v2.zip`, `EMSR715_AOI02_FEP_PRODUCT_v1.zip`, `EMSR715_AOI02_GRA_PRODUCT_v2.zip`, `EMSR715_AOI03_FEP_PRODUCT_v2.zip`, `EMSR715_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,081; `previousObservedEventA` 57; `observedEventL` 3
- `product_type`: `GRA` 1,092; `DEL` 1,036; `FEP` 13
- `event_type`: `8-Wildfire` 2,141
- `obj_desc`: `Forest Fire` 2,141
- `notation`: `Burnt area` 2,081; `Previous burnt area` 57; `Fire Fronts` 3
- `det_method`: `Semi-automatic extraction` 2,042; `Photo-interpretation` 99
- `dmg_src_name`: `WorldView-2` 2,034; `Sentinel-2` 80; `SPOT-6-7` 20; `Sentinel-3` 7

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-observed-event/emsr715-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR715](../README.md).
- AOI outlines: `aoi_number` joins [emsr715-analysis-extent](../emsr715-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR715' selects these rows.
