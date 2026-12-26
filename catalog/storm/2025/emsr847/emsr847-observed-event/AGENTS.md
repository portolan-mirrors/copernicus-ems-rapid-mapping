# emsr847-observed-event: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 13 Santiago de Cuba, 14 Guantanamo, 15 West Jamaica, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 37 Pondside.

Layers `observedEventA`, `floodDepthA`, `modelledEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_GRA_PRODUCT_v1.zip`, `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI14_DEL_PRODUCT_v1.zip`, `EMSR847_AOI15_DEL_PRODUCT_v2.zip`, `EMSR847_AOI16_GRA_MONIT01_v1.zip`, `EMSR847_AOI16_GRA_MONIT02_v1.zip`, `EMSR847_AOI16_GRA_PRODUCT_v1.zip`, `EMSR847_AOI17_GRA_MONIT01_v2.zip`, `EMSR847_AOI17_GRA_MONIT02_v1.zip`, `EMSR847_AOI17_GRA_PRODUCT_v1.zip`, `EMSR847_AOI18_GRA_MONIT01_v1.zip`, `EMSR847_AOI18_GRA_PRODUCT_v1.zip`, `EMSR847_AOI19_GRA_MONIT01_v1.zip`, `EMSR847_AOI19_GRA_PRODUCT_v1.zip`, `EMSR847_AOI20_GRA_MONIT01_v2.zip`, `EMSR847_AOI20_GRA_MONIT02_v1.zip`, `EMSR847_AOI20_GRA_PRODUCT_v1.zip`, `EMSR847_AOI21_GRA_PRODUCT_v1.zip`, `EMSR847_AOI23_GRA_PRODUCT_v1.zip`, `EMSR847_AOI24_GRA_MONIT01_v1.zip`, `EMSR847_AOI24_GRA_PRODUCT_v1.zip`, `EMSR847_AOI25_GRA_PRODUCT_v1.zip`, `EMSR847_AOI26_GRA_MONIT01_v1.zip`, `EMSR847_AOI26_GRA_MONIT02_v1.zip`, `EMSR847_AOI26_GRA_PRODUCT_v1.zip`, `EMSR847_AOI27_GRA_MONIT01_v1.zip`, `EMSR847_AOI27_GRA_PRODUCT_v2.zip`, `EMSR847_AOI28_GRA_PRODUCT_v2.zip`, `EMSR847_AOI29_GRA_MONIT01_v1.zip`, `EMSR847_AOI29_GRA_PRODUCT_v1.zip`, `EMSR847_AOI37_GRA_MONIT01_v1.zip`, `EMSR847_AOI37_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 28,819; `floodDepthA` 3,907; `modelledEventA` 1,171; `observedEventP` 1
- `product_type`: `GRA` 27,572; `DEL` 6,326
- `event_type`: `5-Flood` 29,921; `<null>` 3,907; `6-Mass Movement` 70
- `obj_desc`: `Flash flood` 12,705; `Coastal flood` 12,021; `Riverine flood` 5,195; `Estimated Flood Depth` 3,907; `Landslide` 70
- `notation`: `Flooded area` 25,358; `Flood trace` 4,563; `<null>` 3,907; `Not Applicable` 70
- `det_method`: `Semi-automatic extraction` 27,458; `Modelling` 5,078; `Photo-interpretation` 1,362
- `dmg_src_name`: `Legion` 9,842; `GeoEye-1` 7,654; `Not Applicable` 5,078; `Pleiades Neo` 3,557; `Pleiades-1A-1B` 3,039; `WorldView-2` 2,374; `WorldView-3` 1,106; `RADARSAT-2` 732; `PAZ-1` 516
- `value`: `<null>` 29,991; `Below 0.50` 1,780; `0.50 to 1.00` 961; `1.00 to 2.00` 870; `2.00 to 4.00` 242; `Above 4.00` 54

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-observed-event/emsr847-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR847' selects these rows.
