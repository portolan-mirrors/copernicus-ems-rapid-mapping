# emsr922-observed-event: agent guide

EMSR922, Wildfire in Montenegro and Bosnia and Herzegovina (Bosnia and Herzegovina, Montenegro), activated 2026-08-15. AOIs: 01 Strasevina, 02 Gjerana, 03 Maganik i Velje duboko, 04 Klopot Momce i Krzanja, 05 Krstac.

Layers `observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR922_AOI01_DEL_MONIT01_v1.zip`, `EMSR922_AOI01_DEL_MONIT02_v2.zip`, `EMSR922_AOI01_DEL_MONIT03_v2.zip`, `EMSR922_AOI01_DEL_MONIT04_v1.zip`, `EMSR922_AOI01_DEL_MONIT05_v1.zip`, `EMSR922_AOI01_DEL_MONIT06_v2.zip`, `EMSR922_AOI01_DEL_MONIT07_v1.zip`, `EMSR922_AOI01_DEL_MONIT08_v1.zip`, `EMSR922_AOI01_DEL_MONIT09_v1.zip`, `EMSR922_AOI01_DEL_MONIT10_v1.zip`, `EMSR922_AOI01_DEL_MONIT11_v1.zip`, `EMSR922_AOI01_DEL_MONIT12_v1.zip`, `EMSR922_AOI01_DEL_MONIT13_v1.zip`, `EMSR922_AOI01_DEL_MONIT14_v1.zip`, `EMSR922_AOI01_DEL_MONIT15_v1.zip`, `EMSR922_AOI01_DEL_MONIT16_v1.zip`, `EMSR922_AOI01_DEL_MONIT17_v1.zip`, `EMSR922_AOI01_DEL_MONIT18_v1.zip`, `EMSR922_AOI01_DEL_MONIT19_v1.zip`, `EMSR922_AOI01_DEL_MONIT20_v1.zip`, `EMSR922_AOI01_DEL_MONIT21_v1.zip`, `EMSR922_AOI01_DEL_MONIT22_v1.zip`, `EMSR922_AOI01_DEL_PRODUCT_v1.zip`, `EMSR922_AOI02_DEL_MONIT01_v1.zip`, `EMSR922_AOI02_DEL_MONIT02_v1.zip`, `EMSR922_AOI02_DEL_PRODUCT_v1.zip`, `EMSR922_AOI02_FEP_PRODUCT_v1.zip`, `EMSR922_AOI02_GRA_PRODUCT_v1.zip`, `EMSR922_AOI03_DEL_MONIT01_v1.zip`, `EMSR922_AOI03_DEL_MONIT02_v1.zip`, `EMSR922_AOI03_DEL_MONIT03_v1.zip`, `EMSR922_AOI03_DEL_MONIT04_v1.zip`, `EMSR922_AOI03_DEL_MONIT05_v1.zip`, `EMSR922_AOI03_DEL_MONIT06_v1.zip`, `EMSR922_AOI03_DEL_MONIT07_v1.zip`, `EMSR922_AOI03_DEL_MONIT08_v1.zip`, `EMSR922_AOI03_DEL_MONIT09_v1.zip`, `EMSR922_AOI03_DEL_MONIT10_v1.zip`, `EMSR922_AOI03_DEL_PRODUCT_v1.zip`, `EMSR922_AOI03_FEP_PRODUCT_v1.zip`, `EMSR922_AOI04_DEL_MONIT01_v1.zip`, `EMSR922_AOI04_DEL_MONIT02_v1.zip`, `EMSR922_AOI04_DEL_MONIT03_v1.zip`, `EMSR922_AOI04_DEL_MONIT04_v1.zip`, `EMSR922_AOI04_DEL_MONIT05_v1.zip`, `EMSR922_AOI04_DEL_MONIT06_v1.zip`, `EMSR922_AOI04_DEL_MONIT07_v1.zip`, `EMSR922_AOI04_DEL_PRODUCT_v1.zip`, `EMSR922_AOI04_FEP_PRODUCT_v1.zip`, `EMSR922_AOI04_GRA_MONIT01_v1.zip`, `EMSR922_AOI04_GRA_PRODUCT_v1.zip`, `EMSR922_AOI05_DEL_MONIT01_v1.zip`, `EMSR922_AOI05_DEL_MONIT02_v1.zip`, `EMSR922_AOI05_DEL_MONIT03_v1.zip`, `EMSR922_AOI05_DEL_MONIT04_v1.zip`, `EMSR922_AOI05_DEL_MONIT05_v1.zip`, `EMSR922_AOI05_DEL_MONIT06_v1.zip`, `EMSR922_AOI05_DEL_MONIT07_v1.zip`, `EMSR922_AOI05_DEL_MONIT08_v1.zip`, `EMSR922_AOI05_DEL_MONIT09_v1.zip`, `EMSR922_AOI05_DEL_MONIT10_v1.zip`, `EMSR922_AOI05_DEL_MONIT11_v1.zip`, `EMSR922_AOI05_DEL_PRODUCT_v2.zip`, `EMSR922_AOI05_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 50,123; `observedEventP` 905; `observedEventL` 82; `previousObservedEventA` 24
- `product_type`: `DEL` 49,786; `GRA` 1,034; `FEP` 314
- `event_type`: `8-Wildfire` 51,134
- `obj_desc`: `Forest Fire` 47,630; `Land fire: Brush, bush, Pasture` 3,504
- `notation`: `Burnt area` 50,123; `Active Flames` 905; `Fire Fronts` 82; `Previous burnt area` 24
- `det_method`: `Semi-automatic extraction` 49,886; `Photo-interpretation` 1,248
- `dmg_src_name`: `Legion` 35,446; `WorldView-3` 7,795; `Sentinel-2` 4,208; `SPOT-6-7` 1,622; `WorldView-2` 1,525; `GeoSat-2` 282; `<null>` 256

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-observed-event/emsr922-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR922](../README.md).
- AOI outlines: `aoi_number` joins [emsr922-analysis-extent](../emsr922-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR922' selects these rows.
