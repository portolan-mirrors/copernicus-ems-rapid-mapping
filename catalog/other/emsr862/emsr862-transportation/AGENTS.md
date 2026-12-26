# emsr862-transportation: agent guide

EMSR862, Olympic Winter Games in Italy (Italy), activated 2026-01-29. AOIs: 01 Bormio, 02 Tirano, 03 Lecco, 04 Santa Giulia.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR862_AOI01_REF_PRODUCT_v1.zip`, `EMSR862_AOI02_REF_PRODUCT_v2.zip`, `EMSR862_AOI03_REF_PRODUCT_v1.zip`, `EMSR862_AOI04_REF_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 7,148
- `product_type`: `REF` 7,148
- `notation`: `Not Applicable` 7,148
- `det_method`: `Not Applicable` 7,109; `Photo-interpretation` 39
- `obj_type`: `211-Highways, Streets and Roads` 6,458; `212-Railways` 660; `213-Airfield` 26; `214-Bridges, Elevated Highways, Tunnels and Subways` 4
- `info`: `21122-Local Road` 4,132; `21124-Cart Track` 1,348; `2121-Long-distance railways` 456; `2111-Highways` 365; `21120-Primary Road` 349; `21121-Secondary Road` 264; `21220-Tramway` 107; `21210-Railway Yard` 75; `2130-Airfield runways` 26; `21221-Subway` 22; `2141-Bridges and elevated highways` 4
- `dmg_src_name`: `Not Applicable` 7,148
- `or_src_name`: `Open Street Map` 7,070; `Legion` 76; `WorldView-3` 2

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-transportation/emsr862-transportation.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR862](../README.md).
- AOI outlines: `aoi_number` joins [emsr862-analysis-extent](../emsr862-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
