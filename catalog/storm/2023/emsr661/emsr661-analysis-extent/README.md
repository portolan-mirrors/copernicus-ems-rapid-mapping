# EMSR661 Storm in Myanmar: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR661](https://mapping.emergency.copernicus.eu/activations/EMSR661/), Storm in Myanmar (Storm, Myanmar): 75 features from 13 product package(s), AOI 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon. Rows by `source_layer`: imageFootprintA (62), areaOfInterestA (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR661. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR661] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr661-analysis-extent.parquet` (GeoParquet), `emsr661-analysis-extent.pmtiles` (tiles, layer `emsr661-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (62), `areaOfInterestA` (13) |
| `product_type` | `GRA` (57), `DEL` (18) |
| `obj_type` | `Not Analysed` (35), `Image Footprint` (27), `<null>` (13) |
| `or_src_name` | `Pleiades Neo` (36), `<null>` (15), `Pleiades-1A-1B` (10), `COSMO-SkyMed` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR661 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`. The API gives the event time 2003-05-14 06:00 UTC, more than a year before the activation; the temporal extent starts at the activation time instead. The `event_time` column of the combined collections keeps the delivered value.

- `EMSR661_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR661_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR661_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR661_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR661_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR661_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR661_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR661_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR661_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR661_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR661_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR661_AOI07_DEL_PRODUCT_v2.zip`: AOI 07, Delineation, first product, version 2
- `EMSR661_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-analysis-extent/collection.json).
