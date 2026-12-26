# EMSR738 Wildfire in Bulgaria: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR738](https://mapping.emergency.copernicus.eu/activations/EMSR738/), Wildfire in Bulgaria (Wildfire, Bulgaria): 241 features from 4 product package(s), AOI 01 Gorska Polyana. Rows by `notation`: Burnt area (117), Active Flames (94), Fire Fronts (30). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR738. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR738] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr738-observed-event.parquet` (GeoParquet), `emsr738-observed-event.pmtiles` (tiles, layer `emsr738-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (117), `observedEventP` (94), `observedEventL` (30) |
| `product_type` | `DEL` (201), `GRA` (40) |
| `event_type` | `8-Wildfire` (241) |
| `obj_desc` | `Forest Fire` (241) |
| `notation` | `Burnt area` (117), `Active Flames` (94), `Fire Fronts` (30) |
| `det_method` | `Photo-interpretation` (241) |
| `dmg_src_name` | `WorldView-3` (99), `GeoEye-1` (98), `Sentinel-2` (44) |

## Provenance

From the EMS Rapid Mapping API record of EMSR738 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR738_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR738_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR738_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR738_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr738/emsr738-observed-event/collection.json).
