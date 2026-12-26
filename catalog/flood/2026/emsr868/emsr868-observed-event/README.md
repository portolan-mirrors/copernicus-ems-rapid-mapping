# EMSR868 Flood in Evros River basin, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR868](https://mapping.emergency.copernicus.eu/activations/EMSR868/), Flood in Evros River basin, Greece (Flood, Greece): 19,621 features from 8 product package(s), AOI 01 Orestiada, 02 Feres. Rows by `source_layer`: floodDepthA (9,916), modelledEventA (4,122), maximumFloodExtentA (3,664), and 1 more values (1,919 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR868. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR868] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr868-observed-event.parquet` (GeoParquet), `emsr868-observed-event.pmtiles` (tiles, layer `emsr868-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (9,916), `modelledEventA` (4,122), `maximumFloodExtentA` (3,664), `observedEventA` (1,919) |
| `product_type` | `DEL` (19,621) |
| `event_type` | `<null>` (9,916), `5-Flood` (9,705) |
| `obj_desc` | `Estimated Flood Depth` (9,916), `Riverine flood` (9,705) |
| `notation` | `<null>` (9,916), `Flooded area` (6,041), `Maximum flood extent` (3,664) |
| `det_method` | `Modelling` (17,119), `Semi-automatic extraction` (2,502) |
| `dmg_src_name` | `Not Applicable` (17,702), `Sentinel-1` (1,001), `ICEYE` (483), `TerraSAR-X` (236) |
| `value` | `<null>` (9,705), `Below 0.50` (4,850), `0.50 to 1.00` (2,328), `1.00 to 2.00` (1,447) |

## Provenance

From the EMS Rapid Mapping API record of EMSR868 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR868_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR868_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR868_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR868_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR868_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR868_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR868_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR868_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr868/emsr868-observed-event/collection.json).
