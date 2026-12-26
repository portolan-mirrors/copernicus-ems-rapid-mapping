# EMSR737 Wildfire in Korinthia, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR737](https://mapping.emergency.copernicus.eu/activations/EMSR737/), Wildfire in Korinthia, Greece (Wildfire, Greece): 11 features from 2 product package(s), AOI 01 Stimagka. Rows by `notation`: Burnt area (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR737. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR737] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr737-observed-event.parquet` (GeoParquet), `emsr737-observed-event.pmtiles` (tiles, layer `emsr737-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (11) |
| `product_type` | `DEL` (11) |
| `event_type` | `8-Wildfire` (11) |
| `obj_desc` | `Forest Fire` (11) |
| `notation` | `Burnt area` (11) |
| `det_method` | `Photo-interpretation` (11) |
| `dmg_src_name` | `Pleiades-1A-1B` (7), `Sentinel-2` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR737 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR737_AOI01_DEL_MONIT01_v3.zip`: AOI 01, Delineation, monitoring 1, version 3
- `EMSR737_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr737/emsr737-observed-event/collection.json).
