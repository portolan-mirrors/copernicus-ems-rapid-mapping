# emsr793-analysis-extent: agent guide

EMSR793, Tropical Cyclone JUDE in Mozambique (Mozambique), activated 2025-03-10. AOIs: 01 Monapo, 02 Mogincual.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR793_AOI01_DEL_MONIT01_v1.zip`, `EMSR793_AOI01_DEL_PRODUCT_v1.zip`, `EMSR793_AOI02_DEL_MONIT01_v1.zip`, `EMSR793_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 14; `areaOfInterestA` 4
- `product_type`: `DEL` 18
- `obj_type`: `Image Footprint` 12; `<null>` 4; `Not Analysed - No data` 2
- `or_src_name`: `Sentinel-2` 8; `COSMO-SkyMed Second Generation` 5; `<null>` 4; `Not Applicable` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr793/emsr793-analysis-extent/emsr793-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR793](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR793' selects this activation's. Not in it: `imageFootprintA`.
