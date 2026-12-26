# emsr756-observed-event: agent guide

EMSR756, Flood in South West Poland (Poland, Czechia), activated 2024-09-13. AOIs: 01 Swidnica, 02 Jelenia Gora, 03 Nysa, 04 Raciborz, 05 Ostrava, 06 Wroclaw, 07 Scinawa, 08 Glogow, 09 Boleslawiec, 10 Nowogrod Bobrzanski, 11 Krosno Odrzanskie, 13 Klodzko, 14 Bystrzyca Klodzca, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR756_AOI01_DEL_MONIT01_v1.zip`, `EMSR756_AOI01_DEL_MONIT02_v1.zip`, `EMSR756_AOI01_DEL_PRODUCT_v1.zip`, `EMSR756_AOI02_DEL_MONIT01_v1.zip`, `EMSR756_AOI02_DEL_MONIT02_v1.zip`, `EMSR756_AOI02_DEL_PRODUCT_v2.zip`, `EMSR756_AOI03_DEL_MONIT01_v1.zip`, `EMSR756_AOI03_DEL_MONIT02_v1.zip`, `EMSR756_AOI03_DEL_PRODUCT_v1.zip`, `EMSR756_AOI04_DEL_MONIT01_v1.zip`, `EMSR756_AOI04_DEL_MONIT02_v1.zip`, `EMSR756_AOI04_DEL_PRODUCT_v1.zip`, `EMSR756_AOI05_DEL_MONIT01_v1.zip`, `EMSR756_AOI05_DEL_MONIT02_v1.zip`, `EMSR756_AOI05_DEL_PRODUCT_v1.zip`, `EMSR756_AOI06_DEL_MONIT01_v1.zip`, `EMSR756_AOI06_DEL_PRODUCT_v1.zip`, `EMSR756_AOI07_DEL_MONIT01_v1.zip`, `EMSR756_AOI07_DEL_PRODUCT_v1.zip`, `EMSR756_AOI08_DEL_MONIT01_v1.zip`, `EMSR756_AOI08_DEL_PRODUCT_v3.zip`, `EMSR756_AOI09_DEL_PRODUCT_v1.zip`, `EMSR756_AOI10_DEL_PRODUCT_v1.zip`, `EMSR756_AOI11_DEL_PRODUCT_v1.zip`, `EMSR756_AOI13_GRA_PRODUCT_v1.zip`, `EMSR756_AOI14_GRA_PRODUCT_v1.zip`, `EMSR756_AOI15_GRA_MONIT01_v1.zip`, `EMSR756_AOI15_GRA_PRODUCT_v1.zip`, `EMSR756_AOI16_GRA_PRODUCT_v1.zip`, `EMSR756_AOI17_GRA_PRODUCT_v1.zip`, `EMSR756_AOI18_GRA_PRODUCT_v1.zip`, `EMSR756_AOI19_GRA_MONIT01_v1.zip`, `EMSR756_AOI19_GRA_PRODUCT_v1.zip`, `EMSR756_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 35,952; `observedEventA` 9,234; `maximumFloodExtentA` 8,066
- `product_type`: `DEL` 52,398; `GRA` 854
- `event_type`: `<null>` 35,952; `5-Flood` 17,290; `6-Mass Movement` 10
- `obj_desc`: `Estimated Flood Depth` 35,952; `Riverine flood` 16,772; `Flash flood` 487; `Coastal flood` 31; `Landslide` 10
- `notation`: `<null>` 35,952; `Maximum flood extent` 8,066; `Flooded area` 7,956; `Flood trace` 1,268; `500` 5; `Not Applicable` 5
- `det_method`: `Semi-automatic extraction` 49,472; `2` 2,229; `Photo-interpretation` 1,551
- `dmg_src_name`: `Not Applicable` 44,018; `Sentinel-2` 3,027; `PAZ-1` 2,049; `COSMO-SkyMed Second Generation` 1,650; `Sentinel-1` 1,051; `GeoEye-1` 549; `COSMO-SkyMed` 319; `WorldView-3` 305; `RADARSAT-2` 172; `PlanetScope` 112
- `value`: `<null>` 17,300; `Below 0.50` 12,185; `2.00 - 4.00` 7,694; `0.50 - 1.00` 6,926; `1.00 - 2.00` 4,786; `4.00 - 6.00` 4,361

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-observed-event/emsr756-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR756](../README.md).
- AOI outlines: `aoi_number` joins [emsr756-analysis-extent](../emsr756-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR756' selects these rows.
