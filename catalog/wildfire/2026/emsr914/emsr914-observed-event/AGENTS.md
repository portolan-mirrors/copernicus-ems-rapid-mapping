# emsr914-observed-event: agent guide

EMSR914, Wildfire in Serbia (Serbia), activated 2026-08-08. AOIs: 01 Kraljevo-Maglic-Stolovi Mountain, 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR914_AOI01_DEL_MONIT01_v1.zip`, `EMSR914_AOI01_DEL_MONIT02_v1.zip`, `EMSR914_AOI01_DEL_MONIT03_v1.zip`, `EMSR914_AOI01_DEL_MONIT04_v1.zip`, `EMSR914_AOI01_DEL_MONIT05_v1.zip`, `EMSR914_AOI01_DEL_MONIT06_v1.zip`, `EMSR914_AOI01_DEL_MONIT07_v1.zip`, `EMSR914_AOI01_DEL_MONIT08_v1.zip`, `EMSR914_AOI01_DEL_MONIT09_v1.zip`, `EMSR914_AOI01_DEL_MONIT10_v1.zip`, `EMSR914_AOI01_DEL_MONIT11_v1.zip`, `EMSR914_AOI01_DEL_MONIT12_v1.zip`, `EMSR914_AOI01_DEL_MONIT13_v1.zip`, `EMSR914_AOI01_DEL_MONIT14_v1.zip`, `EMSR914_AOI01_DEL_MONIT15_v1.zip`, `EMSR914_AOI01_DEL_MONIT16_v1.zip`, `EMSR914_AOI01_DEL_PRODUCT_v1.zip`, `EMSR914_AOI01_FEP_PRODUCT_v1.zip`, `EMSR914_AOI02_DEL_MONIT01_v1.zip`, `EMSR914_AOI02_DEL_MONIT02_v1.zip`, `EMSR914_AOI02_DEL_MONIT03_v1.zip`, `EMSR914_AOI02_DEL_MONIT04_v1.zip`, `EMSR914_AOI02_DEL_MONIT05_v1.zip`, `EMSR914_AOI02_DEL_MONIT06_v1.zip`, `EMSR914_AOI02_DEL_MONIT07_v1.zip`, `EMSR914_AOI02_DEL_MONIT08_v2.zip`, `EMSR914_AOI02_DEL_MONIT09_v1.zip`, `EMSR914_AOI02_DEL_MONIT10_v1.zip`, `EMSR914_AOI02_DEL_MONIT11_v1.zip`, `EMSR914_AOI02_DEL_MONIT12_v1.zip`, `EMSR914_AOI02_DEL_MONIT13_v2.zip`, `EMSR914_AOI02_DEL_MONIT14_v1.zip`, `EMSR914_AOI02_DEL_MONIT15_v1.zip`, `EMSR914_AOI02_DEL_PRODUCT_v1.zip`, `EMSR914_AOI02_FEP_PRODUCT_v2.zip`, `EMSR914_AOI02_GRA_PRODUCT_v1.zip`, `EMSR914_AOI03_GRA_PRODUCT_v1.zip`, `EMSR914_AOI04_DEL_MONIT01_v1.zip`, `EMSR914_AOI04_DEL_PRODUCT_v1.zip`, `EMSR914_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 23,154; `observedEventP` 646; `observedEventL` 40
- `product_type`: `DEL` 22,976; `GRA` 549; `FEP` 315
- `event_type`: `8-Wildfire` 23,840
- `obj_desc`: `Forest Fire` 23,840
- `notation`: `Burnt area` 23,154; `Active Flames` 646; `Fire Fronts` 40
- `det_method`: `Semi-automatic extraction` 15,914; `Photo-interpretation` 7,925; `Automatic extraction` 1
- `dmg_src_name`: `Legion` 20,712; `SPOT-6-7` 2,162; `Sentinel-2` 849; `GeoSat-2` 117

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-observed-event/emsr914-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR914](../README.md).
- AOI outlines: `aoi_number` joins [emsr914-analysis-extent](../emsr914-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR914' selects these rows.
