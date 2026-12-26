# EMSR746 Wildfire in Attica region, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventP`, `observedEventA`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR746](https://mapping.emergency.copernicus.eu/activations/EMSR746/), Wildfire in Attica region, Greece (Wildfire, Greece): 361 features from 4 product package(s), AOI 01 Varnavas. Rows by `notation`: Active Flames (173), Burnt area (163), Fire Fronts (21), and 1 more values (4 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR746. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR746] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr746-observed-event.parquet` (GeoParquet), `emsr746-observed-event.pmtiles` (tiles, layer `emsr746-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventP` (173), `observedEventA` (163), `observedEventL` (21), `previousObservedEventA` (4) |
| `product_type` | `DEL` (320), `GRA` (41) |
| `event_type` | `8-Wildfire` (361) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (361) |
| `notation` | `Active Flames` (173), `Burnt area` (163), `Fire Fronts` (21), `Previous burnt area` (4) |
| `det_method` | `Semi-automatic extraction` (235), `Photo-interpretation` (126) |
| `dmg_src_name` | `Sentinel-2` (239), `WorldView-2` (82), `GeoEye-1` (40) |

## Provenance

From the EMS Rapid Mapping API record of EMSR746 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR746_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR746_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR746_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR746_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-observed-event/collection.json).
