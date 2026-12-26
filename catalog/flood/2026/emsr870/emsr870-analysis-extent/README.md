# EMSR870 Flood in Ecuador: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR870](https://mapping.emergency.copernicus.eu/activations/EMSR870/), Flood in Ecuador (Flood, Ecuador): 22 features from 7 product package(s), AOI 05 La Selva, 08 Montalvo, 10 Pedro Carbo, 13 Babahoyo. Rows by `source_layer`: imageFootprintA (15), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR870. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR870] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr870-analysis-extent.parquet` (GeoParquet), `emsr870-analysis-extent.pmtiles` (tiles, layer `emsr870-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (15), `areaOfInterestA` (7) |
| `product_type` | `DEL` (19), `GRA` (3) |
| `obj_type` | `Image Footprint` (15), `<null>` (7) |
| `or_src_name` | `<null>` (7), `Sentinel-1` (7), `Sentinel-2` (4), `ESRI World Imagery` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR870 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR870_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR870_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR870_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR870_AOI08_DEL_PRODUCT_v2.zip`: AOI 08, Delineation, first product, version 2
- `EMSR870_AOI10_DEL_MONIT01_v1.zip`: AOI 10, Delineation, monitoring 1, version 1
- `EMSR870_AOI10_DEL_PRODUCT_v1.zip`: AOI 10, Delineation, first product, version 1
- `EMSR870_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-analysis-extent/collection.json).
