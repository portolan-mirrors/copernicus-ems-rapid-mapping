# EMSR845 Flood in Mexico: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR845](https://mapping.emergency.copernicus.eu/activations/EMSR845/), Flood in Mexico (Flood, Mexico): 241 features from 4 product package(s), AOI 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa, 06 Alamo Tuxpan. Rows by `source_layer`: notAnalysedA (229), imageFootprintA (8), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR845. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR845] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr845-analysis-extent.parquet` (GeoParquet), `emsr845-analysis-extent.pmtiles` (tiles, layer `emsr845-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (229), `imageFootprintA` (8), `areaOfInterestA` (4) |
| `product_type` | `GRA` (238), `DEL` (3) |
| `obj_type` | `Not Analysed` (229), `Image Footprint` (8), `<null>` (4) |
| `or_src_name` | `Legion` (147), `GeoEye-1` (85), `<null>` (4), `ESRI World Imagery` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR845 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR845_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR845_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR845_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR845_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-analysis-extent/collection.json).
