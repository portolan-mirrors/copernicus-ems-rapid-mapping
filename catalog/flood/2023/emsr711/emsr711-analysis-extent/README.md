# EMSR711 Flood in southwestern France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR711](https://mapping.emergency.copernicus.eu/activations/EMSR711/), Flood in southwestern France (Flood, France): 20 features from 6 product package(s), AOI 01 Rochefort, 02 Saintes, 03 Angouleme. Rows by `source_layer`: imageFootprintA (14), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR711. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR711] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr711-analysis-extent.parquet` (GeoParquet), `emsr711-analysis-extent.pmtiles` (tiles, layer `emsr711-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (14), `areaOfInterestA` (6) |
| `product_type` | `DEL` (17), `FEP` (3) |
| `obj_type` | `Image Footprint` (12), `<null>` (6), `Not Analysed - No data` (2) |
| `or_src_name` | `<null>` (6), `Sentinel-2` (5), `COSMO-SkyMed` (4), `Sentinel-1` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR711 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR711_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR711_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR711_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR711_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR711_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR711_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr711/emsr711-analysis-extent/collection.json).
