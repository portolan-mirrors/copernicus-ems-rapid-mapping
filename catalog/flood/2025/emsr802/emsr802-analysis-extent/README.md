# EMSR802 Flood in Romania: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR802](https://mapping.emergency.copernicus.eu/activations/EMSR802/), Flood in Romania (Flood, Romania): 9 features from 3 product package(s), AOI 01 Ghimbav, 02 Lunca Marcusului, 03 Borosneu Mare. Rows by `source_layer`: imageFootprintA (6), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR802. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR802] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr802-analysis-extent.parquet` (GeoParquet), `emsr802-analysis-extent.pmtiles` (tiles, layer `emsr802-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (6), `areaOfInterestA` (3) |
| `product_type` | `DEL` (9) |
| `obj_type` | `Image Footprint` (6), `<null>` (3) |
| `or_src_name` | `Sentinel-1` (3), `<null>` (3), `Sentinel-2` (2), `ESRI World Imagery` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR802 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR802_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR802_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR802_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr802/emsr802-analysis-extent/collection.json).
