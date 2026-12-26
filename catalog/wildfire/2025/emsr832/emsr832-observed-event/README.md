# EMSR832 Wildfires in Zakynthos island, Greece.: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR832](https://mapping.emergency.copernicus.eu/activations/EMSR832/), Wildfires in Zakynthos island, Greece. (Wildfire, Greece): 39 features from 2 product package(s), AOI 01 Zakynthos Island. Rows by `notation`: Burnt area (22), Active Flames (15), Fire Fronts (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR832. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR832] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr832-observed-event.parquet` (GeoParquet), `emsr832-observed-event.pmtiles` (tiles, layer `emsr832-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (22), `observedEventP` (15), `observedEventL` (2) |
| `product_type` | `DEL` (39) |
| `event_type` | `8-Wildfire` (39) |
| `obj_desc` | `Forest Fire` (39) |
| `notation` | `Burnt area` (22), `Active Flames` (15), `Fire Fronts` (2) |
| `det_method` | `Semi-automatic extraction` (22), `Photo-interpretation` (17) |
| `dmg_src_name` | `GeoSat-2` (39) |

## Provenance

From the EMS Rapid Mapping API record of EMSR832 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR832_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR832_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr832/emsr832-observed-event/collection.json).
