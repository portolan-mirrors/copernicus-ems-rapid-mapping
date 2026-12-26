# EMSR791 Snowfall impact in Guria, Georgia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR791](https://mapping.emergency.copernicus.eu/activations/EMSR791/), Snowfall impact in Guria, Georgia (Other, Georgia; event 2025-02-20, activated 2025-02-27): 20 features from 6 product package(s), AOI 01 Sakavia, 02 Dzimiti, 03 Okroskedi, 04 Ozurgeti, 05 Lanchkhuti, 06 Chokhatauri. Rows by `source_layer`: imageFootprintA (14), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR791. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR791] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr791-analysis-extent.parquet` (GeoParquet), `emsr791-analysis-extent.pmtiles` (tiles, layer `emsr791-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (14), `areaOfInterestA` (6) |
| `product_type` | `GRA` (20) |
| `obj_type` | `Image Footprint` (14), `<null>` (6) |
| `or_src_name` | `Pleiades-1A-1B` (12), `<null>` (6), `GeoEye-1` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR791 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-analysis-extent/collection.json).
