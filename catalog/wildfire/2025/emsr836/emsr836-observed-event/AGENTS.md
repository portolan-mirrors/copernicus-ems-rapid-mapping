# emsr836-observed-event: agent guide

EMSR836, Wildfires in Montenegro (Montenegro), activated 2025-08-15. AOIs: 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR836_AOI01_DEL_MONIT01_v1.zip`, `EMSR836_AOI01_DEL_PRODUCT_v1.zip`, `EMSR836_AOI01_FEP_PRODUCT_v1.zip`, `EMSR836_AOI01_GRA_PRODUCT_v2.zip`, `EMSR836_AOI02_DEL_MONIT01_v1.zip`, `EMSR836_AOI02_DEL_PRODUCT_v2.zip`, `EMSR836_AOI02_GRA_PRODUCT_v1.zip`, `EMSR836_AOI03_DEL_PRODUCT_v1.zip`, `EMSR836_AOI03_GRA_PRODUCT_v1.zip`, `EMSR836_AOI04_DEL_MONIT01_v1.zip`, `EMSR836_AOI04_DEL_PRODUCT_v2.zip`, `EMSR836_AOI04_FEP_PRODUCT_v1.zip`, `EMSR836_AOI04_GRA_PRODUCT_v2.zip`, `EMSR836_AOI05_DEL_MONIT01_v1.zip`, `EMSR836_AOI05_DEL_PRODUCT_v1.zip`, `EMSR836_AOI05_FEP_PRODUCT_v1.zip`, `EMSR836_AOI05_GRA_PRODUCT_v1.zip`, `EMSR836_AOI06_FEP_PRODUCT_v1.zip`, `EMSR836_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,111; `observedEventP` 104; `observedEventL` 24
- `product_type`: `DEL` 1,344; `GRA` 671; `FEP` 224
- `event_type`: `8-Wildfire` 2,239
- `obj_desc`: `Forest Fire` 2,239
- `notation`: `Burnt area` 2,111; `Active Flames` 104; `Fire Fronts` 24
- `det_method`: `Semi-automatic extraction` 2,111; `Photo-interpretation` 128
- `dmg_src_name`: `Legion` 908; `SPOT-6-7` 740; `Sentinel-2` 224; `GeoEye-1` 212; `Pleiades Neo` 84; `Pleiades-1A-1B` 71

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-observed-event/emsr836-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR836](../README.md).
- AOI outlines: `aoi_number` joins [emsr836-analysis-extent](../emsr836-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR836' selects these rows.
