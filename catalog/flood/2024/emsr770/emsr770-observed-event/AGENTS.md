# emsr770-observed-event: agent guide

EMSR770, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2024-10-04. AOIs: 01 Konjic, 02 Jablanica, 03 Bakovici.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR770_AOI01_DEL_MONIT01_v1.zip`, `EMSR770_AOI01_GRA_PRODUCT_v2.zip`, `EMSR770_AOI02_GRA_MONIT01_v1.zip`, `EMSR770_AOI02_GRA_MONIT02_v2.zip`, `EMSR770_AOI02_GRA_PRODUCT_v1.zip`, `EMSR770_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 376
- `product_type`: `GRA` 366; `DEL` 10
- `event_type`: `6-Mass Movement` 268; `5-Flood` 108
- `obj_desc`: `Landslide` 135; `Riverine flood` 108; `Mudflow` 67; `Debris, Rockfall` 66
- `notation`: `Not Applicable` 268; `Flood trace` 96; `Erosion` 9; `Flooded area` 3
- `det_method`: `Photo-interpretation` 363; `Semi-automatic extraction` 13
- `dmg_src_name`: `Pleiades-1A-1B` 313; `SPOT-6-7` 63

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-observed-event/emsr770-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR770](../README.md).
- AOI outlines: `aoi_number` joins [emsr770-analysis-extent](../emsr770-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR770' selects these rows.
