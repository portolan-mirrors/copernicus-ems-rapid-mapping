# EMSR899 Wildfire in Saumos, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR899](https://mapping.emergency.copernicus.eu/activations/EMSR899/), Wildfire in Saumos, France (Wildfire, France): 2,379 features from 5 product package(s), AOI 01 Le Porge. Rows by `source_layer`: notAnalysedA (2,362), imageFootprintA (12), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR899. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR899] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr899-analysis-extent.parquet` (GeoParquet), `emsr899-analysis-extent.pmtiles` (tiles, layer `emsr899-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (2,362), `imageFootprintA` (12), `areaOfInterestA` (5) |
| `product_type` | `DEL` (2,130), `GRA` (249) |
| `obj_type` | `Not Analysed` (2,362), `Image Footprint` (11), `<null>` (5), `Not Analysed - No data` (1) |
| `or_src_name` | `Not Applicable` (2,090), `Legion` (278), `<null>` (6), `Sentinel-2` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR899 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR899_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR899_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR899_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR899_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR899_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-analysis-extent/collection.json).
