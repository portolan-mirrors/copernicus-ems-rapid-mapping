# EMSR902 Wildfire in Biscarrosse, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR902](https://mapping.emergency.copernicus.eu/activations/EMSR902/), Wildfire in Biscarrosse, France (Wildfire, France): 2,471 features from 3 product package(s), AOI 01 Biscarrosse. Rows by `notation`: Burnt area (2,410), Active Flames (51), Fire Fronts (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR902. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR902] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr902-observed-event.parquet` (GeoParquet), `emsr902-observed-event.pmtiles` (tiles, layer `emsr902-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,410), `observedEventP` (51), `observedEventL` (10) |
| `product_type` | `GRA` (1,607), `DEL` (864) |
| `event_type` | `8-Wildfire` (2,471) |
| `obj_desc` | `Forest Fire` (2,471) |
| `notation` | `Burnt area` (2,410), `Active Flames` (51), `Fire Fronts` (10) |
| `det_method` | `Semi-automatic extraction` (2,404), `Photo-interpretation` (67) |
| `dmg_src_name` | `Legion` (2,442), `Sentinel-2` (29) |

## Provenance

From the EMS Rapid Mapping API record of EMSR902 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR902_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR902_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR902_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-observed-event/collection.json).
