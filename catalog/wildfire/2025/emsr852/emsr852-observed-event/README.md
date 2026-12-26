# EMSR852 Wildfire in New Caledonia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR852](https://mapping.emergency.copernicus.eu/activations/EMSR852/), Wildfire in New Caledonia (Wildfire, France, New Caledonia): 43 features from 3 product package(s), AOI 01 Isle of Pines. Rows by `notation`: Burnt area (26), Active Flames (17). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR852. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR852] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr852-observed-event.parquet` (GeoParquet), `emsr852-observed-event.pmtiles` (tiles, layer `emsr852-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (26), `observedEventP` (17) |
| `product_type` | `DEL` (37), `GRA` (6) |
| `event_type` | `8-Wildfire` (43) |
| `obj_desc` | `Forest Fire` (43) |
| `notation` | `Burnt area` (26), `Active Flames` (17) |
| `det_method` | `Semi-automatic extraction` (26), `Photo-interpretation` (17) |
| `dmg_src_name` | `PlanetScope` (24), `GeoSat-2` (13), `Legion` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR852 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR852_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR852_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR852_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-observed-event/collection.json).
