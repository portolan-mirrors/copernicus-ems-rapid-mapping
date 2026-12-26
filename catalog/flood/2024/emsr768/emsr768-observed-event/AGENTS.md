# emsr768-observed-event: agent guide

EMSR768, Flood in Croatia and Slovenia (Slovenia, Croatia), activated 2024-10-04. AOIs: 01 Petrinja, 02 Karlovac.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR768_AOI01_DEL_MONIT01_v2.zip`, `EMSR768_AOI01_DEL_MONIT02_v2.zip`, `EMSR768_AOI01_DEL_MONIT03_v1.zip`, `EMSR768_AOI01_DEL_PRODUCT_v1.zip`, `EMSR768_AOI02_DEL_MONIT01_v1.zip`, `EMSR768_AOI02_DEL_MONIT02_v1.zip`, `EMSR768_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 2,754; `maximumFloodExtentA` 1,615; `observedEventA` 997
- `product_type`: `DEL` 5,366
- `event_type`: `<null>` 2,754; `5-Flood` 2,612
- `obj_desc`: `Estimated Flood Depth` 2,754; `Riverine flood` 2,612
- `notation`: `<null>` 2,754; `Maximum flood extent` 1,615; `Flooded area` 997
- `det_method`: `Semi-automatic extraction` 5,366
- `dmg_src_name`: `Not Applicable` 4,369; `COSMO-SkyMed` 534; `COSMO-SkyMed Second Generation` 391; `Sentinel-1` 72
- `value`: `<null>` 2,612; `Below 0.50` 1,440; `0.50 - 1.00` 510; `1.00 - 2.00` 505; `2.00 - 4.00` 158; `4.00 - 6.00` 141

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr768/emsr768-observed-event/emsr768-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR768](../README.md).
- AOI outlines: `aoi_number` joins [emsr768-analysis-extent](../emsr768-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR768' selects these rows.
