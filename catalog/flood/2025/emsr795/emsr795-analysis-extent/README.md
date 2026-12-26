# EMSR795 Flood in Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR795](https://mapping.emergency.copernicus.eu/activations/EMSR795/), Flood in Italy (Flood, Italy): 9 features from 3 product package(s), AOI 02 Sesto Fiorentino, 06 Montelupo. Rows by `source_layer`: imageFootprintA (6), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR795. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR795] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr795-analysis-extent.parquet` (GeoParquet), `emsr795-analysis-extent.pmtiles` (tiles, layer `emsr795-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (6), `areaOfInterestA` (3) |
| `product_type` | `DEL` (6), `GRA` (3) |
| `obj_type` | `Image Footprint` (6), `<null>` (3) |
| `or_src_name` | `<null>` (3), `Sentinel-1` (2), `ESRI World Imagery` (2), `Pleiades-1A-1B` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR795 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR795_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR795_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR795_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-analysis-extent/collection.json).
