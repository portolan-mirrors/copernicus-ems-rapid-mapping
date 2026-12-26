# emsr839-facilities: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 02 Babur, 08 Daruntah Dam, 12 Surdan park.

Layers `facilitiesA`, `facilitiesL`, `facilitiesP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI02_REF_PRODUCT_v1.zip`, `EMSR839_AOI08_REF_PRODUCT_v1.zip`, `EMSR839_AOI12_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 22; `facilitiesL` 8; `facilitiesP` 4
- `product_type`: `REF` 34
- `notation`: `Not Applicable` 34
- `det_method`: `Not Applicable` 23; `Photo-interpretation` 11
- `obj_type`: `24-Other Civil Engineering Works` 18; `22-Pipelines, Communication and Electricity Lines` 8; `215-Harbours, waterways, dams and other waterworks` 7; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2412-Other sport and recreation constructions` 11; `223-Aqueducts, irrigation and cultivation waterworks` 7; `21513-Breakwater` 6; `242-Other civil engineering works not elsewhere classified` 6; `2214-Long-distance electricity lines` 1; `2152-Dams` 1; `2302-Power plant constructions` 1; `2421-Aquaculture` 1
- `dmg_src_name`: `Not Applicable` 34
- `or_src_name`: `Open Street Map` 21; `ESRI World Imagery` 13

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-facilities/emsr839-facilities.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
