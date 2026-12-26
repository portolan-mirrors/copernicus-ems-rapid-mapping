# emsr850-observed-event: agent guide

EMSR850, Flood in  Albania (Albania), activated 2025-11-19. AOIs: 02 Gjirokaster, 03 Mamurras, 05 Novosele, 06 Kune Vain Tale.

Layers `floodDepthA`, `observedEventA`, `modelledEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR850_AOI02_DEL_PRODUCT_v2.zip`, `EMSR850_AOI03_DEL_PRODUCT_v1.zip`, `EMSR850_AOI03_GRA_PRODUCT_v1.zip`, `EMSR850_AOI05_DEL_PRODUCT_v1.zip`, `EMSR850_AOI05_GRA_PRODUCT_v1.zip`, `EMSR850_AOI06_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 3,801; `observedEventA` 1,610; `modelledEventA` 1,276
- `product_type`: `DEL` 6,449; `GRA` 238
- `event_type`: `<null>` 3,801; `5-Flood` 2,886
- `obj_desc`: `Estimated Flood Depth` 3,801; `Riverine flood` 2,886
- `notation`: `<null>` 3,801; `Flooded area` 2,698; `Flood trace` 188
- `det_method`: `Modelling` 5,077; `Semi-automatic extraction` 1,556; `Photo-interpretation` 54
- `dmg_src_name`: `Not Applicable` 5,077; `ICEYE` 1,159; `PlanetScope` 238; `Sentinel-1` 213
- `value`: `<null>` 2,886; `Below 0.50` 1,672; `1.00 to 2.00` 742; `0.50 to 1.00` 662; `2.00 to 4.00` 485; `Above 4.00` 240

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-observed-event/emsr850-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR850](../README.md).
- AOI outlines: `aoi_number` joins [emsr850-analysis-extent](../emsr850-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR850' selects these rows.
