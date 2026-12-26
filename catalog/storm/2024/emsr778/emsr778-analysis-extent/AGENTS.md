# emsr778-analysis-extent: agent guide

EMSR778, Tropical Storm Sara in Honduras (Honduras), activated 2024-11-16. AOIs: 01 Gracias a Dios, 02 Trujillo, 03 Atlantida, 05 San Pedro Sula, 06 Yoro, 09 Choluteca, 10 Choloma, 11 San Esteban, 12 Lepaguare.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR778_AOI01_FEP_PRODUCT_v1.zip`, `EMSR778_AOI02_FEP_PRODUCT_v2.zip`, `EMSR778_AOI03_FEP_PRODUCT_v1.zip`, `EMSR778_AOI05_FEP_PRODUCT_v2.zip`, `EMSR778_AOI06_FEP_PRODUCT_v1.zip`, `EMSR778_AOI09_DEL_PRODUCT_v1.zip`, `EMSR778_AOI10_DEL_PRODUCT_v1.zip`, `EMSR778_AOI11_DEL_PRODUCT_v1.zip`, `EMSR778_AOI12_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 30; `areaOfInterestA` 9
- `product_type`: `FEP` 25; `DEL` 14
- `obj_type`: `Image Footprint` 25; `<null>` 9; `Not Analysed - No data` 5
- `or_src_name`: `Sentinel-2` 13; `Sentinel-1` 12; `<null>` 9; `Not Applicable` 2; `COSMO-SkyMed Second Generation` 2; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr778/emsr778-analysis-extent/emsr778-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR778](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR778' selects this activation's. Not in it: `imageFootprintA`.
