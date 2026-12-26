# emsr837-natural-land-use: agent guide

EMSR837, Wildfires in West Spain (Spain), activated 2025-08-15. AOIs: 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR837_AOI01_GRA_PRODUCT_v1.zip`, `EMSR837_AOI02_GRA_MONIT01_v2.zip`, `EMSR837_AOI02_GRA_PRODUCT_v1.zip`, `EMSR837_AOI03_GRA_PRODUCT_v1.zip`, `EMSR837_AOI04_GRA_MONIT01_v1.zip`, `EMSR837_AOI04_GRA_PRODUCT_v1.zip`, `EMSR837_AOI05_GRA_PRODUCT_v3.zip`, `EMSR837_AOI06_GRA_PRODUCT_v3.zip`, `EMSR837_AOI07_GRA_PRODUCT_v1.zip`, `EMSR837_AOI08_GRA_PRODUCT_v1.zip`, `EMSR837_AOI09_GRA_PRODUCT_v1.zip`, `EMSR837_AOI10_GRA_PRODUCT_v1.zip`, `EMSR837_AOI11_GRA_PRODUCT_v1.zip`, `EMSR837_AOI12_GRA_PRODUCT_v1.zip`, `EMSR837_AOI13_GRA_MONIT01_v1.zip`, `EMSR837_AOI13_GRA_PRODUCT_v2.zip`, `EMSR837_AOI14_GRA_PRODUCT_v1.zip`, `EMSR837_AOI15_GRA_PRODUCT_v1.zip`, `EMSR837_AOI16_GRA_PRODUCT_v2.zip`, `EMSR837_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 87,617
- `product_type`: `GRA` 87,617
- `notation`: `Not Applicable` 87,617
- `det_method`: `Automatic extraction` 87,617
- `damage_gra`: `Affected` 87,617
- `obj_type`: `3-Forests and Semi-natural Areas` 66,400; `2-Agricultural Areas` 20,065; `998-Other` 1,152
- `info`: `311-Broad-leaved forest` 30,019; `322-Moors and heathland` 13,126; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 7,733; `324-Transitional woodland shrub` 7,519; `321-Natural grassland` 4,950; `312-Coniferous forest` 4,323; `211-Non-irrigated arable land` 4,071; `242-Complex cultivation patterns` 3,119; `333-Sparsely vegetated areas` 2,636; `323-Sclerophyllous vegetation` 1,952; `244-Agro-forestry areas` 1,937; `231-Pastures` 1,643; `998-Other` 1,152; `313-Mixed forest` 1,092; `212-Permanently irrigated land` 710; `332-Bare rock` 703; `221-Vineyards` 535; `222-Fruit trees and berry plantations` 254; `334-Burnt areas` 80; `223-Olive groves` 63
- `dmg_src_name`: `SPOT-6-7` 22,161; `WorldView-2` 19,263; `Legion` 16,176; `GeoEye-1` 15,132; `WorldView-3` 13,183; `GeoSat-2` 1,035; `PlanetScope` 667
- `or_src_name`: `CLC` 87,617

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-natural-land-use/emsr837-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR837](../README.md).
- AOI outlines: `aoi_number` joins [emsr837-analysis-extent](../emsr837-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
