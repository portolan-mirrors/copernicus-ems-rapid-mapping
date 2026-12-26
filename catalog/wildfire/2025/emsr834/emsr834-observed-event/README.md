# EMSR834 Wildfire in Chios, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR834](https://mapping.emergency.copernicus.eu/activations/EMSR834/), Wildfire in Chios, Greece (Wildfire, Greece): 1,387 features from 3 product package(s), AOI 01 Volissos. Rows by `notation`: Burnt area (1,310), Active Flames (42), Fire Fronts (27), and 1 more values (8 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR834. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR834] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr834-observed-event.parquet` (GeoParquet), `emsr834-observed-event.pmtiles` (tiles, layer `emsr834-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,310), `observedEventP` (42), `observedEventL` (27), `previousObservedEventA` (8) |
| `product_type` | `DEL` (1,387) |
| `event_type` | `8-Wildfire` (1,387) |
| `obj_desc` | `Forest Fire` (1,387) |
| `notation` | `Burnt area` (1,310), `Active Flames` (42), `Fire Fronts` (27), `Previous burnt area` (8) |
| `det_method` | `Semi-automatic extraction` (1,318), `Photo-interpretation` (69) |
| `dmg_src_name` | `Legion` (506), `Pleiades-1A-1B` (479), `GeoEye-1` (394), `Sentinel-2` (8) |

## Provenance

From the EMS Rapid Mapping API record of EMSR834 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR834_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR834_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR834_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr834/emsr834-observed-event/collection.json).
