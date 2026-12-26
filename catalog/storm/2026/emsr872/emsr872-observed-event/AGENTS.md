# emsr872-observed-event: agent guide

EMSR872, Tropical Cyclone Sinlaku in Micronesia (Micronesia), activated 2026-04-21. AOIs: 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan, 15 Ruo.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR872_AOI01_GRA_PRODUCT_v2.zip`, `EMSR872_AOI02_GRA_MONIT01_v1.zip`, `EMSR872_AOI02_GRA_PRODUCT_v1.zip`, `EMSR872_AOI03_GRA_PRODUCT_v2.zip`, `EMSR872_AOI04_GRA_PRODUCT_v1.zip`, `EMSR872_AOI05_GRA_PRODUCT_v1.zip`, `EMSR872_AOI06_GRA_PRODUCT_v2.zip`, `EMSR872_AOI07_GRA_PRODUCT_v2.zip`, `EMSR872_AOI08_GRA_PRODUCT_v3.zip`, `EMSR872_AOI09_GRA_PRODUCT_v3.zip`, `EMSR872_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 11,204
- `product_type`: `GRA` 11,204
- `event_type`: `998-Other` 11,203; `6-Mass Movement` 1
- `obj_desc`: `Other` 11,203; `Mudflow` 1
- `notation`: `Loss of tree cover` 11,203; `Not Applicable` 1
- `det_method`: `Semi-automatic extraction` 10,891; `Photo-interpretation` 313
- `dmg_src_name`: `WorldView-3` 10,939; `WorldView-2` 194; `Legion` 71

`notation` = `Loss of tree cover` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-observed-event/emsr872-observed-event.parquet')
WHERE "notation" = 'Loss of tree cover'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR872](../README.md).
- AOI outlines: `aoi_number` joins [emsr872-analysis-extent](../emsr872-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR872' selects these rows.
