# emsr664-observed-event: agent guide

EMSR664, Flood in Italy (Italy), activated 2023-05-16. AOIs: 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR664_AOI01_DEL_MONIT01_v1.zip`, `EMSR664_AOI01_DEL_MONIT02_v2.zip`, `EMSR664_AOI01_DEL_MONIT03_v1.zip`, `EMSR664_AOI01_DEL_PRODUCT_v1.zip`, `EMSR664_AOI01_GRA_PRODUCT_v2.zip`, `EMSR664_AOI02_GRA_PRODUCT_v1.zip`, `EMSR664_AOI03_GRA_PRODUCT_v1.zip`, `EMSR664_AOI04_GRA_PRODUCT_v1.zip`, `EMSR664_AOI05_GRA_PRODUCT_v2.zip`, `EMSR664_AOI06_GRA_PRODUCT_v1.zip`, `EMSR664_AOI07_GRA_PRODUCT_v2.zip`, `EMSR664_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 6,347; `previousObservedEventA` 3,254; `observedEventP` 3
- `product_type`: `DEL` 7,753; `GRA` 1,851
- `event_type`: `5-Flood` 9,591; `6-Mass Movement` 13
- `obj_desc`: `Riverine flood` 7,957; `Flash flood` 1,634; `Landslide` 13
- `notation`: `Flooded area` 6,035; `Previous flooded area` 3,254; `Flood trace` 299; `Not Applicable` 13; `Dike breach` 3
- `det_method`: `Semi-automatic extraction` 9,387; `Photo-interpretation` 217
- `dmg_src_name`: `COSMO-SkyMed` 3,551; `PAZ-1` 3,278; `SPOT-6-7` 1,570; `RADARSAT-2` 924; `Pleiades-1A-1B` 206; `Pleiades Neo` 34; `WorldView-2` 29; `Drone Imagery` 12

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-observed-event/emsr664-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR664](../README.md).
- AOI outlines: `aoi_number` joins [emsr664-analysis-extent](../emsr664-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR664' selects these rows.
