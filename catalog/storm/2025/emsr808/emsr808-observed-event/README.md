# EMSR808 Storm in Gironde Coast, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR808](https://mapping.emergency.copernicus.eu/activations/EMSR808/), Storm in Gironde Coast, France (Storm, France): 243 features from 5 product package(s), AOI 01 Lacanau, 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras. Rows by `notation`: Loss of tree cover (243). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR808. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR808] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr808-observed-event.parquet` (GeoParquet), `emsr808-observed-event.pmtiles` (tiles, layer `emsr808-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (243) |
| `product_type` | `GRA` (207), `DEL` (36) |
| `event_type` | `998-Other` (243) |
| `obj_desc` | `Other` (243) |
| `notation` | `Loss of tree cover` (243) |
| `det_method` | `Photo-interpretation` (243) |
| `dmg_src_name` | `Pleiades Neo` (91), `Legion` (86), `SPOT-6-7` (36), `GeoEye-1` (30) |

## Provenance

From the EMS Rapid Mapping API record of EMSR808 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR808_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR808_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR808_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR808_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR808_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-observed-event/collection.json).
