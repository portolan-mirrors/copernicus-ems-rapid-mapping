# emsr754-observed-event: agent guide

EMSR754, Flood in Viet Nam (Viet Nam), activated 2024-09-11. AOIs: 01 Co Tiet, 02 Nong Trang, 03 Hanoi, 04 Ha Long, 05 Hai Phong, 06 Thai Binh, 07 Nam Dinh, 08 Thanh Hoa, 09 Ninh Binh, 10 Hai Duong, 11 Chi Linh.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR754_AOI01_DEL_PRODUCT_v2.zip`, `EMSR754_AOI02_DEL_PRODUCT_v2.zip`, `EMSR754_AOI03_DEL_PRODUCT_v1.zip`, `EMSR754_AOI04_DEL_PRODUCT_v1.zip`, `EMSR754_AOI05_DEL_PRODUCT_v1.zip`, `EMSR754_AOI06_DEL_PRODUCT_v1.zip`, `EMSR754_AOI07_DEL_PRODUCT_v1.zip`, `EMSR754_AOI08_DEL_PRODUCT_v1.zip`, `EMSR754_AOI09_DEL_PRODUCT_v2.zip`, `EMSR754_AOI10_DEL_PRODUCT_v1.zip`, `EMSR754_AOI11_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 8,945; `observedEventA` 2,146
- `product_type`: `DEL` 11,091
- `event_type`: `<null>` 8,945; `5-Flood` 2,146
- `obj_desc`: `Estimated Flood Depth` 8,945; `Riverine flood` 1,312; `Coastal flood` 834
- `notation`: `<null>` 8,945; `Flooded area` 1,868; `Flood trace` 278
- `det_method`: `Semi-automatic extraction` 11,043; `Photo-interpretation` 48
- `dmg_src_name`: `Not Applicable` 8,257; `WorldView-2` 1,091; `Pleiades-1A-1B` 961; `WorldView-3` 742; `GeoEye-1` 40
- `value`: `Below 0.50` 3,296; `<null>` 2,146; `2.00 - 4.00` 1,922; `1.00 - 2.00` 1,410; `0.50 - 1.00` 1,271; `4.00 - 6.00` 1,046

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr754/emsr754-observed-event/emsr754-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR754](../README.md).
- AOI outlines: `aoi_number` joins [emsr754-analysis-extent](../emsr754-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR754' selects these rows.
