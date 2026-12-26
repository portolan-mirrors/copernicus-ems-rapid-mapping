# emsr680-observed-event: agent guide

EMSR680, Flood in Slovenia (Slovenia), activated 2023-08-04. AOIs: 01 Kranj, 03 Zalec, 04 Murska, 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 10 Vucja, 11 Verzej, 12 Krapje, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR680_AOI01_DEL_PRODUCT_v2.zip`, `EMSR680_AOI03_DEL_PRODUCT_v1.zip`, `EMSR680_AOI03_FEP_PRODUCT_v1.zip`, `EMSR680_AOI04_DEL_PRODUCT_v1.zip`, `EMSR680_AOI05_GRA_PRODUCT_v1.zip`, `EMSR680_AOI06_GRA_PRODUCT_v1.zip`, `EMSR680_AOI07_GRA_PRODUCT_v1.zip`, `EMSR680_AOI09_GRA_PRODUCT_v2.zip`, `EMSR680_AOI10_GRA_PRODUCT_v1.zip`, `EMSR680_AOI11_GRA_PRODUCT_v1.zip`, `EMSR680_AOI12_GRA_PRODUCT_v1.zip`, `EMSR680_AOI13_GRA_PRODUCT_v1.zip`, `EMSR680_AOI14_GRA_PRODUCT_v2.zip`, `EMSR680_AOI15_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,815
- `product_type`: `GRA` 1,165; `DEL` 633; `FEP` 17
- `event_type`: `5-Flood` 1,498; `6-Mass Movement` 317
- `obj_desc`: `Riverine flood` 1,498; `Landslide` 317
- `notation`: `Flooded area` 878; `Flood trace` 620; `Not Applicable` 317
- `det_method`: `Photo-interpretation` 1,158; `Semi-automatic extraction` 657
- `dmg_src_name`: `Sentinel-1` 650; `Aerial Imagery` 578; `Pleiades-1A-1B` 558; `WorldView-2` 18; `GeoEye-1` 11

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-observed-event/emsr680-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR680](../README.md).
- AOI outlines: `aoi_number` joins [emsr680-analysis-extent](../emsr680-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR680' selects these rows.
