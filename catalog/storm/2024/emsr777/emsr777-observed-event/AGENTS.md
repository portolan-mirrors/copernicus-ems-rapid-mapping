# emsr777-observed-event: agent guide

EMSR777, Tropical Storm Sara in Belize (Belize), activated 2024-11-15. AOIs: 01 Belize City, 02 San Ignacio, 03 Benque, 04 Maskall, 05 Crooked Tree.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR777_AOI01_DEL_PRODUCT_v1.zip`, `EMSR777_AOI02_DEL_PRODUCT_v1.zip`, `EMSR777_AOI02_GRA_PRODUCT_v1.zip`, `EMSR777_AOI03_GRA_PRODUCT_v2.zip`, `EMSR777_AOI04_DEL_PRODUCT_v1.zip`, `EMSR777_AOI04_GRA_PRODUCT_v1.zip`, `EMSR777_AOI05_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 5,659; `observedEventA` 2,384
- `product_type`: `DEL` 7,695; `GRA` 348
- `event_type`: `<null>` 5,659; `5-Flood` 2,384
- `obj_desc`: `Estimated Flood Depth` 5,659; `Riverine flood` 1,774; `Flash flood` 610
- `notation`: `<null>` 5,659; `Flooded area` 2,208; `Flood trace` 176
- `det_method`: `Semi-automatic extraction` 7,695; `Photo-interpretation` 348
- `dmg_src_name`: `Not Applicable` 5,659; `Sentinel-1` 1,646; `WorldView-2` 262; `WorldView-3` 197; `GeoEye-1` 151; `COSMO-SkyMed Second Generation` 92; `COSMO-SkyMed` 36
- `value`: `Below 0.50` 2,696; `<null>` 2,384; `0.50 - 1.00` 1,351; `1.00 - 2.00` 925; `2.00 - 4.00` 390; `4.00 - 6.00` 297

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-observed-event/emsr777-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR777](../README.md).
- AOI outlines: `aoi_number` joins [emsr777-analysis-extent](../emsr777-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR777' selects these rows.
