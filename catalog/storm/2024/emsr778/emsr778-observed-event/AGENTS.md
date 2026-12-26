# emsr778-observed-event: agent guide

EMSR778, Tropical Storm Sara in Honduras (Honduras), activated 2024-11-16. AOIs: 01 Gracias a Dios, 02 Trujillo, 03 Atlantida, 05 San Pedro Sula, 06 Yoro, 09 Choluteca, 10 Choloma, 11 San Esteban, 12 Lepaguare.

Layers `observedEventA`, `floodDepthA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR778_AOI01_FEP_PRODUCT_v1.zip`, `EMSR778_AOI02_FEP_PRODUCT_v2.zip`, `EMSR778_AOI03_FEP_PRODUCT_v1.zip`, `EMSR778_AOI05_FEP_PRODUCT_v2.zip`, `EMSR778_AOI06_FEP_PRODUCT_v1.zip`, `EMSR778_AOI09_DEL_PRODUCT_v1.zip`, `EMSR778_AOI10_DEL_PRODUCT_v1.zip`, `EMSR778_AOI11_DEL_PRODUCT_v1.zip`, `EMSR778_AOI12_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 5,774; `floodDepthA` 3,964
- `product_type`: `DEL` 4,951; `FEP` 4,787
- `event_type`: `5-Flood` 5,774; `<null>` 3,964
- `obj_desc`: `Estimated Flood Depth` 3,964; `Riverine flood` 3,493; `Coastal flood` 1,973; `Flash flood` 308
- `notation`: `Flooded area` 5,774; `<null>` 3,964
- `det_method`: `Semi-automatic extraction` 9,738
- `dmg_src_name`: `Sentinel-1` 5,309; `Not Applicable` 3,964; `COSMO-SkyMed Second Generation` 465
- `value`: `<null>` 5,774; `Below 0.50` 1,991; `0.50 - 1.00` 813; `1.00 - 2.00` 574; `2.00 - 4.00` 488; `4.00 - 6.00` 98

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr778/emsr778-observed-event/emsr778-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR778](../README.md).
- AOI outlines: `aoi_number` joins [emsr778-analysis-extent](../emsr778-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR778' selects these rows.
