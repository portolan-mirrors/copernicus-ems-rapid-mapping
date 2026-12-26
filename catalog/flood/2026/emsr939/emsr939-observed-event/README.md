# EMSR939 Flood in Manabi, Ecuador: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR939](https://mapping.emergency.copernicus.eu/activations/EMSR939/), Flood in Manabi, Ecuador (Flood, Ecuador): 2,215 features from 3 product package(s), AOI 01 San Vicente. Rows by `notation`: Not Applicable (1,891), Flood trace (324). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR939. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR939] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr939-observed-event.parquet` (GeoParquet), `emsr939-observed-event.pmtiles` (tiles, layer `emsr939-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,215) |
| `product_type` | `GRA` (1,832), `DEL` (383) |
| `event_type` | `6-Mass Movement` (1,891), `5-Flood` (324) |
| `obj_desc` | `Landslide` (1,891), `Flash flood` (321), `Riverine flood` (3) |
| `notation` | `Not Applicable` (1,891), `Flood trace` (324) |
| `det_method` | `Photo-interpretation` (2,215) |
| `dmg_src_name` | `WorldView-3` (1,499), `PlanetScope` (383), `Pleiades Neo` (333) |

## Provenance

From the EMS Rapid Mapping API record of EMSR939 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR939_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR939_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR939_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-observed-event/collection.json).
