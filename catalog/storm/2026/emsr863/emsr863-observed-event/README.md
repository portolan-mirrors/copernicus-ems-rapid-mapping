# EMSR863 Tropical Cyclone FYTIA in  Madagascar: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR863](https://mapping.emergency.copernicus.eu/activations/EMSR863/), Tropical Cyclone FYTIA in  Madagascar (Storm, Madagascar): 1,759 features from 3 product package(s), AOI 02 Manakambahiny, 03 Amboditavolo, 20 Ambato Boeny. Rows by `notation`: Flooded area (1,615), Flood trace (144). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR863. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR863] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr863-observed-event.parquet` (GeoParquet), `emsr863-observed-event.pmtiles` (tiles, layer `emsr863-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,759) |
| `product_type` | `GRA` (1,759) |
| `event_type` | `5-Flood` (1,759) |
| `obj_desc` | `Riverine flood` (1,759) |
| `notation` | `Flooded area` (1,615), `Flood trace` (144) |
| `det_method` | `Semi-automatic extraction` (1,737), `Photo-interpretation` (22) |
| `dmg_src_name` | `Legion` (1,759) |

## Provenance

From the EMS Rapid Mapping API record of EMSR863 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR863_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR863_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR863_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-observed-event/collection.json).
