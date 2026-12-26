# EMSR660 Forest fire in Ulricehamn region, Sweden: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR660](https://mapping.emergency.copernicus.eu/activations/EMSR660/), Forest fire in Ulricehamn region, Sweden (Wildfire, Sweden; event 2023-05-10, activated 2023-05-10): 30 features from 1 product package(s), AOI 01 Nitta. Rows by `source_layer`: imageFootprintA (29), areaOfInterestA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR660. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR660] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr660-analysis-extent.parquet` (GeoParquet), `emsr660-analysis-extent.pmtiles` (tiles, layer `emsr660-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (29), `areaOfInterestA` (1) |
| `product_type` | `DEL` (30) |
| `obj_type` | `Not Analysed` (27), `Image Footprint` (2), `<null>` (1) |
| `or_src_name` | `Pleiades Neo` (28), `Sentinel-2` (1), `<null>` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR660 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr660/emsr660-analysis-extent/collection.json).
