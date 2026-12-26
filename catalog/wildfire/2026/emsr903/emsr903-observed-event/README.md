# EMSR903 Wildfire in Le Kef and Beja Governorates, Tunisia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR903](https://mapping.emergency.copernicus.eu/activations/EMSR903/), Wildfire in Le Kef and Beja Governorates, Tunisia (Wildfire, Tunisia): 779 features from 2 product package(s), AOI 01 Le Kef. Rows by `notation`: Burnt area (762), Active Flames (16), Fire Fronts (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR903. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR903] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr903-observed-event.parquet` (GeoParquet), `emsr903-observed-event.pmtiles` (tiles, layer `emsr903-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (762), `observedEventP` (16), `observedEventL` (1) |
| `product_type` | `DEL` (779) |
| `event_type` | `8-Wildfire` (779) |
| `obj_desc` | `Forest Fire` (779) |
| `notation` | `Burnt area` (762), `Active Flames` (16), `Fire Fronts` (1) |
| `det_method` | `Semi-automatic extraction` (762), `Photo-interpretation` (17) |
| `dmg_src_name` | `Sentinel-2` (779) |

## Provenance

From the EMS Rapid Mapping API record of EMSR903 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR903_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR903_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr903/emsr903-observed-event/collection.json).
