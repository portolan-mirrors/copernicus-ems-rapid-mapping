# emsr720-facilities: agent guide

EMSR720, Flood in Rio Grande Do Sul State, Brazil (Brazil), activated 2024-05-03. AOIs: 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR720_AOI01_GRA_MONIT01_v1.zip`, `EMSR720_AOI01_GRA_PRODUCT_v1.zip`, `EMSR720_AOI02_GRA_PRODUCT_v1.zip`, `EMSR720_AOI03_GRA_PRODUCT_v1.zip`, `EMSR720_AOI04_GRA_MONIT01_v1.zip`, `EMSR720_AOI04_GRA_PRODUCT_v1.zip`, `EMSR720_AOI05_GRA_MONIT01_v3.zip`, `EMSR720_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 20
- `product_type`: `GRA` 20
- `notation`: `Not Applicable` 20
- `det_method`: `Photo-interpretation` 20
- `damage_gra`: `Possibly damaged` 14; `Damaged` 4; `Destroyed` 2
- `obj_type`: `24-Other Civil Engineering Works` 17; `215-Harbours, waterways, dams and other waterworks` 2; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2411-Sports grounds` 7; `2412-Other sport and recreation constructions` 7; `241-Sport and recreation constructions` 3; `2152-Dams` 2; `23027-Power Substation` 1
- `dmg_src_name`: `Pleiades Neo` 17; `WorldView-3` 2; `GeoEye-1` 1
- `or_src_name`: `Open Street Map` 16; `ESRI World Imagery` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-facilities/emsr720-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR720](../README.md).
- AOI outlines: `aoi_number` joins [emsr720-analysis-extent](../emsr720-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
