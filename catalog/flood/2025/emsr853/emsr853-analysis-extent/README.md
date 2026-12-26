# EMSR853 Flood in  Bolivia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR853](https://mapping.emergency.copernicus.eu/activations/EMSR853/), Flood in  Bolivia (Flood, Bolivia; event 2025-12-13, activated 2025-12-16): 128 features from 10 product package(s), AOI 01 Portachuelo, 02 Santa Rosa del Sara, 04 El Torno, 06 Montero, 07 Warnes, 08 La Caranda. Rows by `source_layer`: notAnalysedA (85), imageFootprintA (33), areaOfInterestA (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR853. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR853] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr853-analysis-extent.parquet` (GeoParquet), `emsr853-analysis-extent.pmtiles` (tiles, layer `emsr853-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (85), `imageFootprintA` (33), `areaOfInterestA` (10) |
| `product_type` | `GRA` (100), `DEL` (28) |
| `obj_type` | `Not Analysed` (85), `Image Footprint` (23), `Not Analysed - No data` (10), `<null>` (10) |
| `or_src_name` | `Pleiades-1A-1B` (64), `WorldView-3` (24), `COSMO-SkyMed` (12), `<null>` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR853 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-analysis-extent/collection.json).
