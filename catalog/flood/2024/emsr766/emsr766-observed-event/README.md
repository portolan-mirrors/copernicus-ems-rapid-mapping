# EMSR766 Flood in Croatia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR766](https://mapping.emergency.copernicus.eu/activations/EMSR766/), Flood in Croatia (Flood, Croatia): 9,881 features from 6 product package(s), AOI 01 Osijek, 02 Vukovar. Rows by `source_layer`: floodDepthA (6,326), observedEventA (1,798), maximumFloodExtentA (1,757). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR766. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR766] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr766-observed-event.parquet` (GeoParquet), `emsr766-observed-event.pmtiles` (tiles, layer `emsr766-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (6,326), `observedEventA` (1,798), `maximumFloodExtentA` (1,757) |
| `product_type` | `DEL` (9,881) |
| `event_type` | `<null>` (6,326), `5-Flood` (3,555) |
| `obj_desc` | `Estimated Flood Depth` (6,326), `Riverine flood` (3,555) |
| `notation` | `<null>` (6,326), `Flooded area` (1,798), `Maximum flood extent` (1,757) |
| `det_method` | `Semi-automatic extraction` (9,881) |
| `dmg_src_name` | `Not Applicable` (8,083), `COSMO-SkyMed` (1,365), `PAZ-1` (433) |
| `value` | `<null>` (3,555), `Below 0.50` (3,518), `0.50 - 1.00` (1,847), `1.00 - 2.00` (623) |

## Provenance

From the EMS Rapid Mapping API record of EMSR766 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR766_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR766_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR766_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR766_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR766_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR766_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr766/emsr766-observed-event/collection.json).
