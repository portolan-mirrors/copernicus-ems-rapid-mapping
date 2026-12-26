# EMSR684 Flood in Sweden: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR684](https://mapping.emergency.copernicus.eu/activations/EMSR684/), Flood in Sweden (Flood, Sweden): 18 features from 5 product package(s), AOI 01 Mora, 05 Marma, 06 Soderfors, 07 Tarnsjo, 08 Sundborn. Rows by `source_layer`: imageFootprintA (13), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR684. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR684] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr684-analysis-extent.parquet` (GeoParquet), `emsr684-analysis-extent.pmtiles` (tiles, layer `emsr684-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (13), `areaOfInterestA` (5) |
| `product_type` | `DEL` (18) |
| `obj_type` | `Image Footprint` (11), `<null>` (5), `Not Analysed - No data` (2) |
| `or_src_name` | `COSMO-SkyMed` (5), `<null>` (5), `Pleiades-1A-1B` (4), `RADARSAT-2` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR684 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR684_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR684_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR684_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR684_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR684_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr684/emsr684-analysis-extent/collection.json).
