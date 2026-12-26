# EMSR850 Flood in  Albania: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR850](https://mapping.emergency.copernicus.eu/activations/EMSR850/), Flood in  Albania (Flood, Albania): 109 features from 6 product package(s), AOI 02 Gjirokaster, 03 Mamurras, 05 Novosele, 06 Kune Vain Tale. Rows by `source_layer`: notAnalysedA (87), imageFootprintA (16), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR850. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR850] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr850-analysis-extent.parquet` (GeoParquet), `emsr850-analysis-extent.pmtiles` (tiles, layer `emsr850-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (87), `imageFootprintA` (16), `areaOfInterestA` (6) |
| `product_type` | `GRA` (93), `DEL` (16) |
| `obj_type` | `Not Analysed` (87), `Image Footprint` (12), `<null>` (6), `Not Analysed - No data` (4) |
| `or_src_name` | `PlanetScope` (89), `ICEYE` (7), `<null>` (6), `Sentinel-2` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR850 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR850_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR850_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR850_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR850_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR850_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR850_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-analysis-extent/collection.json).
