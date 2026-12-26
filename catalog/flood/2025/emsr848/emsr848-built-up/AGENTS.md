# emsr848-built-up: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 02 Tam Ky, 03 Da Nang, 05 West Hue, 06 East Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu.

Layers `builtUpP`, `builtUpA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI02_GRA_PRODUCT_v1.zip`, `EMSR848_AOI03_GRA_PRODUCT_v1.zip`, `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`, `EMSR848_AOI08_GRA_PRODUCT_v1.zip`, `EMSR848_AOI09_GRA_PRODUCT_v1.zip`, `EMSR848_AOI10_GRA_PRODUCT_v1.zip`, `EMSR848_AOI11_GRA_PRODUCT_v1.zip`, `EMSR848_AOI12_GRA_PRODUCT_v1.zip`, `EMSR848_AOI13_GRA_PRODUCT_v1.zip`, `EMSR848_AOI14_GRA_PRODUCT_v1.zip`, `EMSR848_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `builtUpP` 26,376; `builtUpA` 13,039
- `product_type`: `GRA` 26,376; `REF` 13,039
- `notation`: `Building point` 26,376; `Building block` 13,039
- `det_method`: `Not Applicable` 14,016; `Semi-automatic extraction` 13,914; `Photo-interpretation` 11,485
- `damage_gra`: `Possibly damaged` 17,080; `<null>` 13,039; `Damaged` 9,244; `Destroyed` 52
- `obj_type`: `11-Residential Buildings` 37,313; `995-Unclassified` 1,381; `12-Non-residential Buildings` 721
- `info`: `997-Not Applicable` 38,805; `127-Other non-residential buildings` 192; `1280-Cemetery` 168; `1251-Industrial buildings` 86; `1263-School, university and research buildings` 85; `1264-Hospital or institutional care buildings` 22; `1211-Hotel buildings` 9; `1241-Communication buildings, stations, terminals and associated buildings` 9; `1262-Museums and libraries` 9; `1221-Institutional` 7; `123-Wholesale and retail trade buildings` 7; `122-Office buildings` 5; `1261-Public entertainment buildings` 5; `1272-Buildings used as places of worship and for religious activities` 2; `1273-Historic or protected monuments` 1; `1223-Fire station` 1; `1279-Military` 1; `1222-Police station` 1
- `dmg_src_name`: `Legion` 24,819; `Not Applicable` 13,039; `GeoEye-1` 845; `WorldView-2` 712
- `or_src_name`: `Legion` 14,096; `Open Street Map` 11,413; `SPOT-6-7` 8,573; `Overture` 3,181; `Overture Maps` 1,065; `Overturemaps` 636; `GeoEye-1` 353; `ESRI World Imagery` 98

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-built-up/emsr848-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../../combined/built-up-damage/README.md); `activation` = 'EMSR848' selects these rows.
