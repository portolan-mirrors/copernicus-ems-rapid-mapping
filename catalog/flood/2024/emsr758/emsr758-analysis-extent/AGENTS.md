# emsr758-analysis-extent: agent guide

EMSR758, Flood in Galati and Vaslui counties, Romania (Romania), activated 2024-09-14. AOIs: 03 Pechea.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR758_AOI03_DEL_MONIT01_v1.zip`, `EMSR758_AOI03_DEL_PRODUCT_v1.zip`, `EMSR758_AOI03_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 3
- `product_type`: `DEL` 6; `FEP` 2
- `obj_type`: `Image Footprint` 5; `<null>` 3
- `or_src_name`: `<null>` 3; `Sentinel-2` 2; `Sentinel-1` 1; `COSMO-SkyMed Second Generation` 1; `PAZ-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr758/emsr758-analysis-extent/emsr758-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR758](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR758' selects this activation's. Not in it: `imageFootprintA`.
