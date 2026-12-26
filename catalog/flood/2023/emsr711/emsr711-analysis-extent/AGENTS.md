# emsr711-analysis-extent: agent guide

EMSR711, Flood in southwestern France (France), activated 2023-12-14. AOIs: 01 Rochefort, 02 Saintes, 03 Angouleme.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR711_AOI01_DEL_MONIT01_v1.zip`, `EMSR711_AOI01_DEL_PRODUCT_v2.zip`, `EMSR711_AOI01_FEP_PRODUCT_v1.zip`, `EMSR711_AOI02_DEL_MONIT01_v1.zip`, `EMSR711_AOI02_DEL_PRODUCT_v2.zip`, `EMSR711_AOI03_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 14; `areaOfInterestA` 6
- `product_type`: `DEL` 17; `FEP` 3
- `obj_type`: `Image Footprint` 12; `<null>` 6; `Not Analysed - No data` 2
- `or_src_name`: `<null>` 6; `Sentinel-2` 5; `COSMO-SkyMed` 4; `Sentinel-1` 2; `RADARSAT-2` 2; `TERRASAR-X` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr711/emsr711-analysis-extent/emsr711-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR711](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR711' selects this activation's. Not in it: `imageFootprintA`.
