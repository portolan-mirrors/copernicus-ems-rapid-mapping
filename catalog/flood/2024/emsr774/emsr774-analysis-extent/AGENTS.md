# emsr774-analysis-extent: agent guide

EMSR774, Floods in Veracruz, Mexico (Mexico), activated 2024-10-29. AOIs: 01 Tlacotalpan, 02 Minatitlan.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR774_AOI01_DEL_MONIT01_v1.zip`, `EMSR774_AOI01_DEL_MONIT02_v1.zip`, `EMSR774_AOI01_DEL_MONIT03_v1.zip`, `EMSR774_AOI01_DEL_MONIT04_v1.zip`, `EMSR774_AOI01_DEL_PRODUCT_v1.zip`, `EMSR774_AOI02_DEL_MONIT01_v1.zip`, `EMSR774_AOI02_DEL_MONIT02_v1.zip`, `EMSR774_AOI02_DEL_MONIT03_v1.zip`, `EMSR774_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 26; `areaOfInterestA` 9
- `product_type`: `DEL` 35
- `obj_type`: `Image Footprint` 22; `<null>` 9; `Not Analysed - No data` 4
- `or_src_name`: `Sentinel-2` 13; `<null>` 9; `Sentinel-1` 7; `COSMO-SkyMed` 4; `COSMO-SkyMed Second Generation` 1; `Not Applicable` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr774/emsr774-analysis-extent/emsr774-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR774](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR774' selects this activation's. Not in it: `imageFootprintA`.
