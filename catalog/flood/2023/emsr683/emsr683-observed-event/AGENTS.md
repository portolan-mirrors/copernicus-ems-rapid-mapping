# emsr683-observed-event: agent guide

EMSR683, Flood in Norway (Norway), activated 2023-08-08. AOIs: 01 Vagamo, 02 Selsverket, 03 Ringebu, 04 Segalstad, 05 Fagernes, 06 Hemsedal, 07 Bromma, 08 Dokka, 09 Honefoss, 11 Bismo, 12 Fossbergom, 13 Tessand, 14 Otta, 15 Kvam, 16 Kvikne, 17 Frya, 18 Skabu, 20 Aurdal, 21 Ulnes, 22 Bagn, 23 Al.

Layers `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR683_AOI01_DEL_MONIT01_v2.zip`, `EMSR683_AOI01_DEL_PRODUCT_v2.zip`, `EMSR683_AOI02_DEL_MONIT01_v2.zip`, `EMSR683_AOI02_DEL_PRODUCT_v1.zip`, `EMSR683_AOI03_DEL_MONIT01_v1.zip`, `EMSR683_AOI03_DEL_PRODUCT_v2.zip`, `EMSR683_AOI04_DEL_PRODUCT_v1.zip`, `EMSR683_AOI05_DEL_PRODUCT_v2.zip`, `EMSR683_AOI06_DEL_MONIT01_v2.zip`, `EMSR683_AOI06_DEL_PRODUCT_v1.zip`, `EMSR683_AOI07_DEL_PRODUCT_v1.zip`, `EMSR683_AOI08_DEL_MONIT01_v3.zip`, `EMSR683_AOI08_DEL_PRODUCT_v2.zip`, `EMSR683_AOI09_DEL_PRODUCT_v2.zip`, `EMSR683_AOI11_DEL_PRODUCT_v2.zip`, `EMSR683_AOI12_DEL_PRODUCT_v1.zip`, `EMSR683_AOI13_DEL_PRODUCT_v1.zip`, `EMSR683_AOI14_DEL_PRODUCT_v1.zip`, `EMSR683_AOI15_DEL_PRODUCT_v1.zip`, `EMSR683_AOI16_DEL_PRODUCT_v1.zip`, `EMSR683_AOI17_DEL_PRODUCT_v1.zip`, `EMSR683_AOI18_DEL_PRODUCT_v1.zip`, `EMSR683_AOI20_DEL_PRODUCT_v2.zip`, `EMSR683_AOI21_DEL_PRODUCT_v2.zip`, `EMSR683_AOI22_DEL_PRODUCT_v1.zip`, `EMSR683_AOI23_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,923; `previousObservedEventA` 855
- `product_type`: `DEL` 2,778
- `event_type`: `5-Flood` 2,594; `6-Mass Movement` 184
- `obj_desc`: `Riverine flood` 2,564; `Landslide` 184; `Flash flood` 30
- `notation`: `Flooded area` 1,733; `Previous flooded area` 855; `Not Applicable` 184; `Flood trace` 6
- `det_method`: `Semi-automatic extraction` 2,402; `Photo-interpretation` 376
- `dmg_src_name`: `TERRASAR-X` 1,227; `RADARSAT-2` 849; `PAZ-1` 359; `COSMO-SkyMed` 112; `Pleiades Neo` 93; `Pleiades-1A-1B` 58; `WorldView-2` 36; `GeoEye-1` 34; `WorldView-3` 10

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr683/emsr683-observed-event/emsr683-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR683](../README.md).
- AOI outlines: `aoi_number` joins [emsr683-analysis-extent](../emsr683-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR683' selects these rows.
