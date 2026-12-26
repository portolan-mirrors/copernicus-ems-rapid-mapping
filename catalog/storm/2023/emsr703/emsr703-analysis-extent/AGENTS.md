# emsr703-analysis-extent: agent guide

EMSR703, Tropical cyclone OTIS-23 in Acapulco, Mexico (Mexico), activated 2023-10-26. AOIs: 01 Acapulco Coast, 02 Acapulco Inland.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR703_AOI01_GRA_MONIT01_v2.zip`, `EMSR703_AOI01_GRA_PRODUCT_v1.zip`, `EMSR703_AOI02_GRA_MONIT01_v2.zip`, `EMSR703_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 42; `areaOfInterestA` 4
- `product_type`: `GRA` 46
- `obj_type`: `Not Analysed` 24; `Image Footprint` 12; `Not Analysed - No data` 6; `<null>` 4
- `or_src_name`: `Pleiades Neo` 33; `<null>` 5; `ESRI World Imagery` 4; `WorldView-3` 3; `Not Applicable` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-analysis-extent/emsr703-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR703](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR703' selects this activation's. Not in it: `imageFootprintA`.
