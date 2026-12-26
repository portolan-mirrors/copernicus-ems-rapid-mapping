# EMSR773 Flood in Valencia Region, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR773](https://mapping.emergency.copernicus.eu/activations/EMSR773/), Flood in Valencia Region, Spain (Flood, Spain; event 2024-10-29, activated 2024-10-29): 861 features from 38 product package(s), AOI 01 Valencia province, 02 Plana de Utiel, 03 Horta Sud, 04 Algemesi, 05 Letur, 06 Castellon province, 07 Fuenterrobles, 08 Caudete de las Fuentes, 09 Chera, 10 Cheste, 11 Yatova, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna. Rows by `source_layer`: imageFootprintA (823), areaOfInterestA (38). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR773. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR773] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr773-analysis-extent.parquet` (GeoParquet), `emsr773-analysis-extent.pmtiles` (tiles, layer `emsr773-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (823), `areaOfInterestA` (38) |
| `product_type` | `DEL` (728), `GRA` (133) |
| `obj_type` | `Not Analysed` (731), `Image Footprint` (85), `<null>` (38), `Not Analysed - No data` (7) |
| `or_src_name` | `Sentinel-2` (539), `GeoEye-1` (184), `<null>` (38), `Worldview-2` (24) |

## Provenance

From the EMS Rapid Mapping API record of EMSR773 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-analysis-extent/collection.json).
