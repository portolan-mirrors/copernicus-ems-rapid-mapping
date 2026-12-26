# EMSR928 Storm in Lombardy, Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR928](https://mapping.emergency.copernicus.eu/activations/EMSR928/), Storm in Lombardy, Italy (Storm, Italy): 21 features from 7 product package(s), AOI 01 Spino d'Adda, 02 Cremona, 03 Sospiro, 04 Piadena. Rows by `source_layer`: imageFootprintA (14), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR928. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR928] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr928-analysis-extent.parquet` (GeoParquet), `emsr928-analysis-extent.pmtiles` (tiles, layer `emsr928-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (14), `areaOfInterestA` (7) |
| `product_type` | `GRA` (21) |
| `obj_type` | `Image Footprint` (14), `<null>` (7) |
| `or_src_name` | `ESRI World Imagery` (7), `<null>` (7), `Plane Imagery` (4), `Legion` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR928 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR928_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR928_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR928_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR928_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR928_AOI03_GRA_MONIT01_v2.zip`: AOI 03, Grading, monitoring 1, version 2
- `EMSR928_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR928_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-analysis-extent/collection.json).
