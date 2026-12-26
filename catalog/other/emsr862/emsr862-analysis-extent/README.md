# EMSR862 Olympic Winter Games in Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR862](https://mapping.emergency.copernicus.eu/activations/EMSR862/), Olympic Winter Games in Italy (Other, Italy): 12 features from 4 product package(s), AOI 01 Bormio, 02 Tirano, 03 Lecco, 04 Santa Giulia. Rows by `source_layer`: imageFootprintA (8), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR862. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR862] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr862-analysis-extent.parquet` (GeoParquet), `emsr862-analysis-extent.pmtiles` (tiles, layer `emsr862-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (8), `areaOfInterestA` (4) |
| `product_type` | `REF` (12) |
| `obj_type` | `Image Footprint` (8), `<null>` (4) |
| `or_src_name` | `<null>` (4), `Legion` (3), `Pleiades Neo` (3), `WorldView-3` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR862 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR862_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR862_AOI02_REF_PRODUCT_v2.zip`: AOI 02, Reference, first product, version 2
- `EMSR862_AOI03_REF_PRODUCT_v1.zip`: AOI 03, Reference, first product, version 1
- `EMSR862_AOI04_REF_PRODUCT_v2.zip`: AOI 04, Reference, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-analysis-extent/collection.json).
