# emsr848-facilities: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 05 West Hue, 06 East Hue, 13 Thuy Luong.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`, `EMSR848_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 160; `facilitiesL` 80
- `product_type`: `REF` 239; `GRA` 1
- `notation`: `Not Applicable` 240
- `det_method`: `Not Applicable` 240
- `damage_gra`: `<null>` 239; `Damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 124; `22-Pipelines, Communication and Electricity Lines` 73; `23-Complex Constructions on Industrial Sites` 24; `215-Harbours, waterways, dams and other waterworks` 19
- `info`: `2214-Long-distance electricity lines` 70; `2411-Sports grounds` 52; `2412-Other sport and recreation constructions` 50; `2421-Aquaculture` 22; `2152-Dams` 16; `2301-Constructions for mining or extraction` 14; `23022-Power plant constructionsÂ Solar` 6; `221-Long-distance pipelines, communication and electricity lines` 3; `2302-Power plant constructions` 3; `21513-Breakwater` 3; `23027-Power Substation` 1
- `dmg_src_name`: `Not Applicable` 239; `Legion` 1
- `or_src_name`: `Open Street Map` 198; `SPOT-6-7` 42

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-facilities/emsr848-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
