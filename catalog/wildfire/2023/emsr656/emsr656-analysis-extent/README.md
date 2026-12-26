# EMSR656 Fire in Castellon and Teruel provinces, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR656](https://mapping.emergency.copernicus.eu/activations/EMSR656/), Fire in Castellon and Teruel provinces, Spain (Wildfire, Spain; event 2023-03-23, activated 2023-03-24): 27 features from 5 product package(s), AOI 01 Villanueva de Viver. Rows by `source_layer`: imageFootprintA (22), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR656. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR656] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr656-analysis-extent.parquet` (GeoParquet), `emsr656-analysis-extent.pmtiles` (tiles, layer `emsr656-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (22), `areaOfInterestA` (5) |
| `product_type` | `DEL` (20), `GRA` (5), `FEP` (2) |
| `obj_type` | `Image Footprint` (12), `Not Analysed - No data` (10), `<null>` (5) |
| `or_src_name` | `SPOT-6-7` (12), `GeoEye-1` (6), `<null>` (5), `Sentinel-2` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR656 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-analysis-extent/collection.json).
