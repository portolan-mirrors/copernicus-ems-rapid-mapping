# emsr844-observed-event: agent guide

EMSR844, Flood in Viet Nam (Viet Nam), activated 2025-10-11. AOIs: 01 Quang Chau.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR844_AOI01_DEL_MONIT01_v1.zip`, `EMSR844_AOI01_DEL_MONIT02_v2.zip`, `EMSR844_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 6,797; `modelledEventA` 1,091; `maximumFloodExtentA` 590; `observedEventA` 510
- `product_type`: `DEL` 8,988
- `event_type`: `<null>` 6,797; `5-Flood` 2,191
- `obj_desc`: `Estimated Flood Depth` 6,797; `Riverine flood` 2,191
- `notation`: `<null>` 6,797; `Flooded area` 1,601; `Maximum flood extent` 590
- `det_method`: `Modelling` 8,478; `Semi-automatic extraction` 510
- `dmg_src_name`: `Not Applicable` 8,478; `COSMO-SkyMed` 251; `Sentinel-2` 146; `ICEYE` 113
- `value`: `2.00 to 4.00` 2,692; `<null>` 2,191; `1.00 to 2.00` 1,659; `Below 0.50` 1,357; `0.50 to 1.00` 1,089

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr844/emsr844-observed-event/emsr844-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR844](../README.md).
- AOI outlines: `aoi_number` joins [emsr844-analysis-extent](../emsr844-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR844' selects these rows.
