# EMSR702 Tropical Cyclone LOLA in Vanuatu and Solomon Islands: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR702](https://mapping.emergency.copernicus.eu/activations/EMSR702/), Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Storm, Vanuatu): 797 features from 12 product package(s), AOI 02 Walarano, 03 Tikopia, 04 Utupua, 05 Nendo, 08 Maewo, 10 Leviamp, 12 Lakatori, 13 Pentecoste, 14 Ambrym. Rows by `source_layer`: imageFootprintA (785), areaOfInterestA (12). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR702. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR702] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr702-analysis-extent.parquet` (GeoParquet), `emsr702-analysis-extent.pmtiles` (tiles, layer `emsr702-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (785), `areaOfInterestA` (12) |
| `product_type` | `GRA` (797) |
| `obj_type` | `Not Analysed` (738), `Image Footprint` (38), `<null>` (12), `Not Analysed - No data` (9) |
| `or_src_name` | `Pleiades-1A-1B` (414), `WorldView-2` (122), `Not Applicable` (122), `GeoEye-1` (89) |

## Provenance

From the EMS Rapid Mapping API record of EMSR702 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR702_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR702_AOI03_GRA_MONIT01_v3.zip`: AOI 03, Grading, monitoring 1, version 3
- `EMSR702_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR702_AOI05_GRA_MONIT01_v2.zip`: AOI 05, Grading, monitoring 1, version 2
- `EMSR702_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR702_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR702_AOI10_GRA_PRODUCT_v2.zip`: AOI 10, Grading, first product, version 2
- `EMSR702_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR702_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR702_AOI13_GRA_PRODUCT_v2.zip`: AOI 13, Grading, first product, version 2
- `EMSR702_AOI14_GRA_MONIT01_v1.zip`: AOI 14, Grading, monitoring 1, version 1
- `EMSR702_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-analysis-extent/collection.json).
