# emsr847-built-up: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 30 Darliston, 31 Albert Town, 32 St Anns Bay, 33 Gayle, 34 Port Antonio, 35 Mandeville, 36 Orange Bay, 37 Pondside, 38 Belmont, 39 White House.

Layers `builtUpP`, `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`, `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI16_GRA_MONIT01_v1.zip`, `EMSR847_AOI16_GRA_MONIT02_v1.zip`, `EMSR847_AOI16_GRA_PRODUCT_v1.zip`, `EMSR847_AOI17_GRA_MONIT01_v2.zip`, `EMSR847_AOI17_GRA_MONIT02_v1.zip`, `EMSR847_AOI17_GRA_PRODUCT_v1.zip`, `EMSR847_AOI18_GRA_MONIT01_v1.zip`, `EMSR847_AOI18_GRA_PRODUCT_v1.zip`, `EMSR847_AOI19_GRA_MONIT01_v1.zip`, `EMSR847_AOI19_GRA_PRODUCT_v1.zip`, `EMSR847_AOI20_GRA_MONIT01_v2.zip`, `EMSR847_AOI20_GRA_MONIT02_v1.zip`, `EMSR847_AOI20_GRA_PRODUCT_v1.zip`, `EMSR847_AOI21_GRA_PRODUCT_v1.zip`, `EMSR847_AOI23_GRA_PRODUCT_v1.zip`, `EMSR847_AOI24_GRA_MONIT01_v1.zip`, `EMSR847_AOI24_GRA_PRODUCT_v1.zip`, `EMSR847_AOI25_GRA_PRODUCT_v1.zip`, `EMSR847_AOI26_GRA_MONIT01_v1.zip`, `EMSR847_AOI26_GRA_MONIT02_v1.zip`, `EMSR847_AOI26_GRA_PRODUCT_v1.zip`, `EMSR847_AOI27_GRA_MONIT01_v1.zip`, `EMSR847_AOI27_GRA_PRODUCT_v2.zip`, `EMSR847_AOI28_GRA_PRODUCT_v2.zip`, `EMSR847_AOI29_GRA_MONIT01_v1.zip`, `EMSR847_AOI29_GRA_PRODUCT_v1.zip`, `EMSR847_AOI30_GRA_MONIT01_v1.zip`, `EMSR847_AOI30_GRA_PRODUCT_v1.zip`, `EMSR847_AOI31_GRA_MONIT01_v1.zip`, `EMSR847_AOI31_GRA_PRODUCT_v1.zip`, `EMSR847_AOI32_GRA_MONIT01_v1.zip`, `EMSR847_AOI32_GRA_PRODUCT_v1.zip`, `EMSR847_AOI33_GRA_PRODUCT_v1.zip`, `EMSR847_AOI34_GRA_PRODUCT_v1.zip`, `EMSR847_AOI35_GRA_PRODUCT_v1.zip`, `EMSR847_AOI36_GRA_PRODUCT_v1.zip`, `EMSR847_AOI37_GRA_MONIT01_v1.zip`, `EMSR847_AOI37_GRA_PRODUCT_v1.zip`, `EMSR847_AOI38_GRA_PRODUCT_v1.zip`, `EMSR847_AOI39_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 88,985; `builtUpA` 9,017
- `product_type`: `GRA` 73,306; `REF` 24,696
- `notation`: `Building point` 88,985; `Building block` 9,016; `Not Applicable` 1
- `det_method`: `Photo-interpretation` 74,141; `Not Applicable` 20,234; `Semi-automatic extraction` 3,627
- `damage_gra`: `Damaged` 30,883; `Possibly damaged` 26,865; `<null>` 24,696; `Destroyed` 15,558
- `obj_type`: `11-Residential Buildings` 62,117; `995-Unclassified` 27,702; `12-Non-residential Buildings` 8,183
- `info`: `997-Not Applicable` 89,818; `127-Other non-residential buildings` 5,644; `1274-Other buildings not elsewhere classified` 900; `1251-Industrial buildings` 437; `123-Wholesale and retail trade buildings` 330; `1263-School, university and research buildings` 309; `1264-Hospital or institutional care buildings` 145; `122-Office buildings` 112; `1211-Hotel buildings` 76; `125-Industrial buildings and warehouses` 56; `1279-Military` 41; `121-Hotels and similar buildings` 40; `1271-Non-residential farm buildings` 36; `1280-Cemetery` 24; `1272-Buildings used as places of worship and for religious activities` 16; `1261-Public entertainment buildings` 4; `1241-Communication buildings, stations, terminals and associated buildings` 4; `1222-Police station` 4; `1221-Institutional` 3; `1223-Fire station` 3
- `dmg_src_name`: `GeoEye-1` 26,201; `Not Applicable` 24,696; `Legion` 23,436; `Pleiades-1A-1B` 14,448; `Pleiades Neo` 4,007; `WorldView-3` 3,230; `WorldView-2` 1,984
- `or_src_name`: `Open Street Map` 69,593; `ESRI World Imagery` 12,540; `WorldView-3` 8,164; `GeoEye-1` 3,730; `WorldView-2` 1,697; `Pleiades-1A-1B` 1,252; `Pleiades Neo` 462; `Overture` 297; `Legion` 267

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-built-up/emsr847-built-up.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR847' selects these rows.
