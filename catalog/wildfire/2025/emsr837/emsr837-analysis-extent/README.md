# EMSR837 Wildfires in West Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR837](https://mapping.emergency.copernicus.eu/activations/EMSR837/), Wildfires in West Spain (Wildfire, Spain; event 2025-08-15, activated 2025-08-15): 33,750 features from 68 product package(s), AOI 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos. Rows by `source_layer`: notAnalysedA (33,520), imageFootprintA (162), areaOfInterestA (68). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR837. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR837] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr837-analysis-extent.parquet` (GeoParquet), `emsr837-analysis-extent.pmtiles` (tiles, layer `emsr837-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (33,520), `imageFootprintA` (162), `areaOfInterestA` (68) |
| `product_type` | `DEL` (31,438), `GRA` (2,310), `FEP` (2) |
| `obj_type` | `Not Analysed` (33,520), `Image Footprint` (148), `<null>` (68), `Not Analysed - No data` (14) |
| `or_src_name` | `Legion` (15,734), `SPOT-6-7` (10,417), `Sentinel-2` (2,805), `WorldView-2` (2,547) |

## Provenance

From the EMS Rapid Mapping API record of EMSR837 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-analysis-extent/collection.json).
