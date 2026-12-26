# EMSR790 Storm in La Reunion, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR790](https://mapping.emergency.copernicus.eu/activations/EMSR790/), Storm in La Reunion, France (Storm, France): 110 features from 2 product package(s), AOI 02 Saint Denis, 03 Saint Benoit. Rows by `source_layer`: imageFootprintA (108), areaOfInterestA (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR790. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR790] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr790-analysis-extent.parquet` (GeoParquet), `emsr790-analysis-extent.pmtiles` (tiles, layer `emsr790-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (108), `areaOfInterestA` (2) |
| `product_type` | `GRA` (110) |
| `obj_type` | `Not Analysed` (103), `Image Footprint` (5), `<null>` (2) |
| `or_src_name` | `WorldView-3` (105), `<null>` (2), `WorldView-2` (1), `ESRI World Imagery` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR790 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR790_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR790_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-analysis-extent/collection.json).
