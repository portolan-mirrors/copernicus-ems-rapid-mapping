# EMSR894 Wildfire in Fontainebleau, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR894](https://mapping.emergency.copernicus.eu/activations/EMSR894/), Wildfire in Fontainebleau, France (Wildfire, France): 5,682 features from 5 product package(s), AOI 01 Fontainebleau. Rows by `notation`: Burnt area (5,612), Active Flames (56), Fire Fronts (14). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR894. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR894] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr894-observed-event.parquet` (GeoParquet), `emsr894-observed-event.pmtiles` (tiles, layer `emsr894-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (5,612), `observedEventP` (56), `observedEventL` (14) |
| `product_type` | `DEL` (5,173), `FEP` (337), `GRA` (172) |
| `event_type` | `8-Wildfire` (5,682) |
| `obj_desc` | `Forest Fire` (5,682) |
| `notation` | `Burnt area` (5,612), `Active Flames` (56), `Fire Fronts` (14) |
| `det_method` | `Semi-automatic extraction` (5,612), `Photo-interpretation` (70) |
| `dmg_src_name` | `Legion` (5,090), `Sentinel-2` (337), `GeoSat-2` (255) |

## Provenance

From the EMS Rapid Mapping API record of EMSR894 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR894_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR894_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR894_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR894_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR894_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-observed-event/collection.json).
