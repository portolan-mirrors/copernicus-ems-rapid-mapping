# EMSR709 Wildfires in Bolivia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR709](https://mapping.emergency.copernicus.eu/activations/EMSR709/), Wildfires in Bolivia (Wildfire, Bolivia; event 2023-11-20, activated 2023-11-21): 722 features from 1 product package(s), AOI 01 Pilón Lajas. Rows by `source_layer`: imageFootprintA (721), areaOfInterestA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR709. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR709] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr709-analysis-extent.parquet` (GeoParquet), `emsr709-analysis-extent.pmtiles` (tiles, layer `emsr709-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (721), `areaOfInterestA` (1) |
| `product_type` | `DEL` (722) |
| `obj_type` | `Not Analysed` (717), `Image Footprint` (2), `Not Analysed - No data` (2), `<null>` (1) |
| `or_src_name` | `SPOT-6-7` (720), `<null>` (1), `Sentinel-2` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR709 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr709/emsr709-analysis-extent/collection.json).
