# emsr856-observed-event: agent guide

EMSR856, Flood in  Albania and Montenegro (Albania, Montenegro), activated 2026-01-09. AOIs: 01 Velipoje, 02 Spiten, 03 Balldren, 04 Fusje-Mamurrass, 05 Durres, 06 Bishan, 07 Skadar Lake, 08 Seman River, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North, 13 Golubovci.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR856_AOI01_DEL_MONIT01_v2.zip`, `EMSR856_AOI01_DEL_PRODUCT_v2.zip`, `EMSR856_AOI02_DEL_PRODUCT_v2.zip`, `EMSR856_AOI03_DEL_MONIT01_v2.zip`, `EMSR856_AOI03_DEL_PRODUCT_v1.zip`, `EMSR856_AOI03_GRA_PRODUCT_v1.zip`, `EMSR856_AOI04_DEL_PRODUCT_v1.zip`, `EMSR856_AOI04_GRA_PRODUCT_v1.zip`, `EMSR856_AOI05_DEL_PRODUCT_v2.zip`, `EMSR856_AOI06_DEL_PRODUCT_v2.zip`, `EMSR856_AOI06_GRA_PRODUCT_v1.zip`, `EMSR856_AOI07_DEL_MONIT01_v1.zip`, `EMSR856_AOI07_DEL_PRODUCT_v1.zip`, `EMSR856_AOI08_DEL_PRODUCT_v2.zip`, `EMSR856_AOI09_GRA_PRODUCT_v1.zip`, `EMSR856_AOI10_GRA_PRODUCT_v1.zip`, `EMSR856_AOI11_GRA_PRODUCT_v1.zip`, `EMSR856_AOI12_GRA_PRODUCT_v1.zip`, `EMSR856_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 11,360; `observedEventA` 8,279; `modelledEventA` 4,532; `maximumFloodExtentA` 2,313
- `product_type`: `DEL` 20,758; `GRA` 5,726
- `event_type`: `5-Flood` 15,124; `<null>` 11,360
- `obj_desc`: `Riverine flood` 14,855; `Estimated Flood Depth` 11,360; `Flash flood` 269
- `notation`: `Flooded area` 12,057; `<null>` 11,360; `Maximum flood extent` 2,313; `Flood trace` 754
- `det_method`: `Modelling` 18,205; `Semi-automatic extraction` 8,024; `Photo-interpretation` 255
- `dmg_src_name`: `Not Applicable` 18,205; `WorldView-2` 3,986; `Sentinel-1` 1,670; `Pleiades-1A-1B` 1,550; `COSMO-SkyMed Second Generation` 883; `Legion` 190
- `value`: `<null>` 15,124; `Below 0.50` 5,699; `0.50 to 1.00` 2,216; `1.00 to 2.00` 1,991; `2.00 to 4.00` 1,320; `Above 4.00` 134

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-observed-event/emsr856-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR856](../README.md).
- AOI outlines: `aoi_number` joins [emsr856-analysis-extent](../emsr856-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR856' selects these rows.
