# emsr734-analysis-extent: agent guide

EMSR734, Tropical Cyclone BERYL-24, Caribbean and Central America. (Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica), activated 2024-07-01. AOIs: 02 Carriacou, 03 Petite Martinique, 04 Union Island, 06 Mayreau, 07 Canouan, 08 Mustique, 09 Bequia, 12 Salt Savannah, 17 Campeche.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR734_AOI02_GRA_PRODUCT_v2.zip`, `EMSR734_AOI03_GRA_PRODUCT_v1.zip`, `EMSR734_AOI04_GRA_PRODUCT_v3.zip`, `EMSR734_AOI06_GRA_PRODUCT_v3.zip`, `EMSR734_AOI07_GRA_PRODUCT_v1.zip`, `EMSR734_AOI08_GRA_PRODUCT_v1.zip`, `EMSR734_AOI09_GRA_PRODUCT_v2.zip`, `EMSR734_AOI12_GRA_PRODUCT_v2.zip`, `EMSR734_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 149; `areaOfInterestA` 9
- `product_type`: `GRA` 158
- `obj_type`: `Not Analysed` 129; `Image Footprint` 19; `<null>` 9; `Not Analysed - No data` 1
- `or_src_name`: `Pleiades-1A-1B` 65; `GeoEye-1` 48; `WorldView-2` 17; `Not Applicable` 12; `<null>` 9; `ESRI World Imagery` 5; `Pleiades Neo` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-analysis-extent/emsr734-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR734](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR734' selects this activation's. Not in it: `imageFootprintA`.
