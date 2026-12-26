# emsr845-transportation: agent guide

EMSR845, Flood in Mexico (Mexico), activated 2025-10-13. AOIs: 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR845_AOI02_GRA_PRODUCT_v1.zip`, `EMSR845_AOI03_GRA_PRODUCT_v1.zip`, `EMSR845_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 11,442; `transportationA` 2
- `product_type`: `GRA` 11,444
- `notation`: `Not Applicable` 11,444
- `det_method`: `Photo-interpretation` 9,796; `Not Applicable` 1,648
- `damage_gra`: `No visible damage` 9,451; `Not Analysed` 1,772; `Possibly damaged` 204; `Damaged` 10; `Destroyed` 7
- `obj_type`: `211-Highways, Streets and Roads` 11,440; `213-Airfield` 3; `212-Railways` 1
- `info`: `21122-Local Road` 9,922; `21124-Cart Track` 884; `21121-Secondary Road` 360; `21120-Primary Road` 208; `2111-Highways` 66; `2130-Airfield runways` 2; `2121-Long-distance railways` 1; `21312-Helipad` 1
- `dmg_src_name`: `GeoEye-1` 6,730; `Legion` 4,714
- `or_src_name`: `Open Street Map` 11,444

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-transportation/emsr845-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR845](../README.md).
- AOI outlines: `aoi_number` joins [emsr845-analysis-extent](../emsr845-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
