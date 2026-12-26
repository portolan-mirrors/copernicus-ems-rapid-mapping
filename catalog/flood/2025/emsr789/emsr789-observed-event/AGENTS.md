# emsr789-observed-event: agent guide

EMSR789, Flood in Ecuador (Ecuador), activated 2025-02-26. AOIs: 01 Tosagua, 02 Portoviejo, 05 Poza Honda dam, 06 Pinas, 11 Olmedo.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR789_AOI01_DEL_MONIT01_v1.zip`, `EMSR789_AOI01_DEL_MONIT02_v1.zip`, `EMSR789_AOI01_DEL_MONIT03_v1.zip`, `EMSR789_AOI01_DEL_MONIT04_v1.zip`, `EMSR789_AOI01_DEL_MONIT05_v1.zip`, `EMSR789_AOI01_DEL_PRODUCT_v1.zip`, `EMSR789_AOI02_DEL_MONIT01_v2.zip`, `EMSR789_AOI02_DEL_MONIT02_v1.zip`, `EMSR789_AOI02_DEL_MONIT03_v1.zip`, `EMSR789_AOI02_DEL_MONIT04_v1.zip`, `EMSR789_AOI02_DEL_MONIT05_v1.zip`, `EMSR789_AOI02_DEL_PRODUCT_v2.zip`, `EMSR789_AOI05_DEL_MONIT01_v1.zip`, `EMSR789_AOI05_DEL_PRODUCT_v1.zip`, `EMSR789_AOI06_GRA_PRODUCT_v2.zip`, `EMSR789_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 3,223; `maximumFloodExtentA` 3,198; `observedEventA` 2,984
- `product_type`: `DEL` 8,982; `GRA` 423
- `event_type`: `5-Flood` 5,842; `<null>` 3,223; `6-Mass Movement` 340
- `obj_desc`: `Coastal flood` 4,349; `Estimated Flood Depth` 3,223; `Riverine flood` 1,493; `Landslide` 338; `Mudflow` 2
- `notation`: `<null>` 3,223; `Maximum flood extent` 3,198; `Flooded area` 2,565; `Not Applicable` 340; `Flood trace` 79
- `det_method`: `Semi-automatic extraction` 8,982; `Photo-interpretation` 423
- `dmg_src_name`: `Not Applicable` 6,421; `Sentinel-1` 950; `COSMO-SkyMed Second Generation` 898; `Pleiades-1A-1B` 423; `PAZ-1` 383; `COSMO-SkyMed` 330
- `value`: `<null>` 6,182; `Below 0.50` 2,653; `0.50 - 1.00` 328; `1.00 - 2.00` 120; `2.00 - 4.00` 90; `4.00 - 6.00` 32

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-observed-event/emsr789-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR789](../README.md).
- AOI outlines: `aoi_number` joins [emsr789-analysis-extent](../emsr789-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR789' selects these rows.
