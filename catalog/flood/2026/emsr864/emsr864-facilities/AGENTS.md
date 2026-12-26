# emsr864-facilities: agent guide

EMSR864, Flood in Portugal and Spain (Portugal), activated 2026-02-03. AOIs: 19 Marinha Grande North, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira.

Layers `facilitiesA`, `facilitiesL`, `facilitiesP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR864_AOI19_GRA_PRODUCT_v1.zip`, `EMSR864_AOI21_GRA_PRODUCT_v1.zip`, `EMSR864_AOI22_GRA_PRODUCT_v1.zip`, `EMSR864_AOI23_GRA_PRODUCT_v1.zip`, `EMSR864_AOI24_GRA_PRODUCT_v1.zip`, `EMSR864_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 290; `facilitiesL` 11; `facilitiesP` 11
- `product_type`: `GRA` 312
- `notation`: `Not Applicable` 312
- `det_method`: `Photo-interpretation` 312
- `damage_gra`: `Damaged` 290; `Possibly damaged` 21; `Destroyed` 1
- `obj_type`: `23-Complex Constructions on Industrial Sites` 271; `24-Other Civil Engineering Works` 29; `22-Pipelines, Communication and Electricity Lines` 10; `215-Harbours, waterways, dams and other waterworks` 2
- `info`: `23022-Power plant constructionsÂ Solar` 267; `242-Other civil engineering works not elsewhere classified` 13; `2412-Other sport and recreation constructions` 12; `2214-Long-distance electricity lines` 8; `2302-Power plant constructions` 3; `2420-Dump site` 3; `221-Long-distance pipelines, communication and electricity lines` 2; `23011-Water Well` 1; `21512-Settling Basin` 1; `2411-Sports grounds` 1; `2152-Dams` 1
- `dmg_src_name`: `Legion` 312
- `or_src_name`: `Legion` 284; `Open Street Map` 22; `ESRI World Imagery` 6

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-facilities/emsr864-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR864](../README.md).
- AOI outlines: `aoi_number` joins [emsr864-analysis-extent](../emsr864-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
