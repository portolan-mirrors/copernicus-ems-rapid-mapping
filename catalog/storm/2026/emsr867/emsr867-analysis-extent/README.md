# EMSR867 Tropical Cyclone GEZANI-26 in Madagascar: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR867](https://mapping.emergency.copernicus.eu/activations/EMSR867/), Tropical Cyclone GEZANI-26 in Madagascar (Storm, Madagascar; event 2026-02-10, activated 2026-02-11): 128 features from 9 product package(s), AOI 01 Toamasina, 02 Mahavelona, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West. Rows by `source_layer`: notAnalysedA (100), imageFootprintA (19), areaOfInterestA (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR867. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR867] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr867-analysis-extent.parquet` (GeoParquet), `emsr867-analysis-extent.pmtiles` (tiles, layer `emsr867-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (100), `imageFootprintA` (19), `areaOfInterestA` (9) |
| `product_type` | `GRA` (128) |
| `obj_type` | `Not Analysed` (100), `Image Footprint` (19), `<null>` (9) |
| `or_src_name` | `Pleiades-1A-1B` (64), `Legion` (34), `WorldView-3` (11), `<null>` (9) |

## Provenance

From the EMS Rapid Mapping API record of EMSR867 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-analysis-extent/collection.json).
