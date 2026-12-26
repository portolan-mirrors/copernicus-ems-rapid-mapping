# emsr839-built-up: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park.

Layers `builtUpP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI01_REF_PRODUCT_v1.zip`, `EMSR839_AOI02_REF_PRODUCT_v1.zip`, `EMSR839_AOI05_GRA_PRODUCT_v2.zip`, `EMSR839_AOI05_REF_PRODUCT_v1.zip`, `EMSR839_AOI06_REF_PRODUCT_v1.zip`, `EMSR839_AOI07_GRA_MONIT01_v2.zip`, `EMSR839_AOI07_REF_PRODUCT_v1.zip`, `EMSR839_AOI08_REF_PRODUCT_v1.zip`, `EMSR839_AOI09_GRA_PRODUCT_v1.zip`, `EMSR839_AOI09_REF_PRODUCT_v1.zip`, `EMSR839_AOI10_GRA_MONIT01_v1.zip`, `EMSR839_AOI10_REF_PRODUCT_v2.zip`, `EMSR839_AOI11_REF_PRODUCT_v2.zip`, `EMSR839_AOI12_GRA_PRODUCT_v2.zip`, `EMSR839_AOI12_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 85,081
- `product_type`: `REF` 82,159; `GRA` 2,922
- `notation`: `Building point` 85,081
- `det_method`: `Not Applicable` 54,020; `Photo-interpretation` 31,061
- `damage_gra`: `<null>` 82,159; `Possibly damaged` 1,215; `Destroyed` 1,090; `Damaged` 617
- `obj_type`: `11-Residential Buildings` 83,476; `12-Non-residential Buildings` 1,605
- `info`: `997-Not Applicable` 83,474; `127-Other non-residential buildings` 1,208; `1279-Military` 340; `1272-Buildings used as places of worship and for religious activities` 27; `1274-Other buildings not elsewhere classified` 21; `1263-School, university and research buildings` 6; `1280-Cemetery` 2; `1251-Industrial buildings` 1; `123-Wholesale and retail trade buildings` 1; `126-Public entertainment, education, hospital or institutional care buildings` 1
- `dmg_src_name`: `Not Applicable` 82,159; `WorldView-2` 2,032; `WorldView-3` 448; `Pleiades Neo` 392; `Legion` 50
- `or_src_name`: `ESRI World Imagery` 41,730; `WorldView-2` 18,974; `Legion` 10,094; `Pleiades-1A-1B` 6,360; `WorldView-3` 5,125; `Open Street Map` 2,790; `Pleiades Neo` 8

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-built-up/emsr839-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR839' selects these rows.
