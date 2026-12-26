# emsr928-analysis-extent: agent guide

EMSR928, Storm in Lombardy, Italy (Italy), activated 2026-09-02. AOIs: 01 Spino d'Adda, 02 Cremona, 03 Sospiro, 04 Piadena.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR928_AOI01_GRA_MONIT01_v1.zip`, `EMSR928_AOI01_GRA_PRODUCT_v1.zip`, `EMSR928_AOI02_GRA_MONIT01_v1.zip`, `EMSR928_AOI02_GRA_PRODUCT_v1.zip`, `EMSR928_AOI03_GRA_MONIT01_v2.zip`, `EMSR928_AOI04_GRA_MONIT01_v1.zip`, `EMSR928_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 14; `areaOfInterestA` 7
- `product_type`: `GRA` 21
- `obj_type`: `Image Footprint` 14; `<null>` 7
- `or_src_name`: `ESRI World Imagery` 7; `<null>` 7; `Plane Imagery` 4; `Legion` 2; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-analysis-extent/emsr928-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR928](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR928' selects this activation's. Not in it: `imageFootprintA`.
