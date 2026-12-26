# emsr851-built-up: agent guide

EMSR851, Flood in  Sri Lanka (Sri Lanka), activated 2025-12-01. AOIs: 01 Colombo, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 15 Moragahakanda, 17 Saliyawewa, 19 Chemmalai, 20 Kaluwa Vaadi.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR851_AOI01_GRA_MONIT01_v1.zip`, `EMSR851_AOI01_GRA_PRODUCT_v1.zip`, `EMSR851_AOI04_GRA_PRODUCT_v1.zip`, `EMSR851_AOI05_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT02_v1.zip`, `EMSR851_AOI06_GRA_PRODUCT_v1.zip`, `EMSR851_AOI07_GRA_PRODUCT_v1.zip`, `EMSR851_AOI08_GRA_PRODUCT_v1.zip`, `EMSR851_AOI09_GRA_PRODUCT_v1.zip`, `EMSR851_AOI10_GRA_PRODUCT_v1.zip`, `EMSR851_AOI11_GRA_PRODUCT_v1.zip`, `EMSR851_AOI15_GRA_PRODUCT_v1.zip`, `EMSR851_AOI17_GRA_PRODUCT_v1.zip`, `EMSR851_AOI19_GRA_PRODUCT_v1.zip`, `EMSR851_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 21,068
- `product_type`: `GRA` 21,068
- `notation`: `Building point` 21,068
- `det_method`: `Photo-interpretation` 17,385; `Not Applicable` 3,683
- `damage_gra`: `Possibly damaged` 20,408; `Damaged` 418; `Destroyed` 242
- `obj_type`: `11-Residential Buildings` 20,861; `995-Unclassified` 138; `12-Non-residential Buildings` 69
- `info`: `997-Not Applicable` 20,999; `1251-Industrial buildings` 37; `123-Wholesale and retail trade buildings` 9; `1263-School, university and research buildings` 6; `127-Other non-residential buildings` 4; `1252-Reservoirs, silos and warehouses` 3; `1241-Communication buildings, stations, terminals and associated buildings` 3; `122-Office buildings` 2; `1261-Public entertainment buildings` 2; `1274-Other buildings not elsewhere classified` 2; `125-Industrial buildings and warehouses` 1
- `dmg_src_name`: `Pleiades Neo` 11,721; `WorldView-3` 4,608; `Pleiades-1A-1B` 2,883; `GeoEye` 1,179; `GeoEye-1` 549; `WorldView-2` 113; `Legion` 15
- `or_src_name`: `Open Street Map` 19,226; `ESRI World Imagery` 1,272; `Pleiades Neo` 506; `WorldView-2` 51; `WorldView-3` 13

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-built-up/emsr851-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR851](../README.md).
- AOI outlines: `aoi_number` joins [emsr851-analysis-extent](../emsr851-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR851' selects these rows.
