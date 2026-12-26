# emsr768-analysis-extent: agent guide

EMSR768, Flood in Croatia and Slovenia (Slovenia, Croatia), activated 2024-10-04. AOIs: 01 Petrinja, 02 Karlovac.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR768_AOI01_DEL_MONIT01_v2.zip`, `EMSR768_AOI01_DEL_MONIT02_v2.zip`, `EMSR768_AOI01_DEL_MONIT03_v1.zip`, `EMSR768_AOI01_DEL_PRODUCT_v1.zip`, `EMSR768_AOI02_DEL_MONIT01_v1.zip`, `EMSR768_AOI02_DEL_MONIT02_v1.zip`, `EMSR768_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 22; `areaOfInterestA` 7
- `product_type`: `DEL` 29
- `obj_type`: `Image Footprint` 15; `Not Analysed - No data` 7; `<null>` 7
- `or_src_name`: `COSMO-SkyMed` 7; `<null>` 7; `Sentinel-2` 7; `COSMO-SkyMed Second Generation` 6; `Not Applicable` 1; `Sentinel-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr768/emsr768-analysis-extent/emsr768-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR768](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR768' selects this activation's. Not in it: `imageFootprintA`.
