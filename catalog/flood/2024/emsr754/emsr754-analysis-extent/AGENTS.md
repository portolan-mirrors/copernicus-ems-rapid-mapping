# emsr754-analysis-extent: agent guide

EMSR754, Flood in Viet Nam (Viet Nam), activated 2024-09-11. AOIs: 01 Co Tiet, 02 Nong Trang, 03 Hanoi, 04 Ha Long, 05 Hai Phong, 06 Thai Binh, 07 Nam Dinh, 08 Thanh Hoa, 09 Ninh Binh, 10 Hai Duong, 11 Chi Linh.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR754_AOI01_DEL_PRODUCT_v2.zip`, `EMSR754_AOI02_DEL_PRODUCT_v2.zip`, `EMSR754_AOI03_DEL_PRODUCT_v1.zip`, `EMSR754_AOI04_DEL_PRODUCT_v1.zip`, `EMSR754_AOI05_DEL_PRODUCT_v1.zip`, `EMSR754_AOI06_DEL_PRODUCT_v1.zip`, `EMSR754_AOI07_DEL_PRODUCT_v1.zip`, `EMSR754_AOI08_DEL_PRODUCT_v1.zip`, `EMSR754_AOI09_DEL_PRODUCT_v2.zip`, `EMSR754_AOI10_DEL_PRODUCT_v1.zip`, `EMSR754_AOI11_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 833; `areaOfInterestA` 11
- `product_type`: `DEL` 844
- `obj_type`: `Not Analysed` 809; `Image Footprint` 22; `<null>` 11; `Not Analysed - No data` 2
- `or_src_name`: `WorldView-2` 393; `WorldView-3` 238; `Pleiades-1A-1B` 152; `GeoEye-1` 39; `<null>` 11; `PlanetScope` 9; `ESRI World Imagery` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr754/emsr754-analysis-extent/emsr754-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR754](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR754' selects this activation's. Not in it: `imageFootprintA`.
