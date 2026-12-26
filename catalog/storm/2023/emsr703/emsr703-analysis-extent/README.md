# EMSR703 Tropical cyclone OTIS-23 in Acapulco, Mexico: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR703](https://mapping.emergency.copernicus.eu/activations/EMSR703/), Tropical cyclone OTIS-23 in Acapulco, Mexico (Storm, Mexico): 46 features from 4 product package(s), AOI 01 Acapulco Coast, 02 Acapulco Inland. Rows by `source_layer`: imageFootprintA (42), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR703. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR703] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr703-analysis-extent.parquet` (GeoParquet), `emsr703-analysis-extent.pmtiles` (tiles, layer `emsr703-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (42), `areaOfInterestA` (4) |
| `product_type` | `GRA` (46) |
| `obj_type` | `Not Analysed` (24), `Image Footprint` (12), `Not Analysed - No data` (6), `<null>` (4) |
| `or_src_name` | `Pleiades Neo` (33), `<null>` (5), `ESRI World Imagery` (4), `WorldView-3` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR703 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR703_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR703_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR703_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR703_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-analysis-extent/collection.json).
