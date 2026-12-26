# EMSR683 Flood in Norway: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR683](https://mapping.emergency.copernicus.eu/activations/EMSR683/), Flood in Norway (Flood, Norway; event 2023-08-08, activated 2023-08-08): 143 features from 26 product package(s), AOI 01 Vagamo, 02 Selsverket, 03 Ringebu, 04 Segalstad, 05 Fagernes, 06 Hemsedal, 07 Bromma, 08 Dokka, 09 Honefoss, 11 Bismo, 12 Fossbergom, 13 Tessand, 14 Otta, 15 Kvam, 16 Kvikne, 17 Frya, 18 Skabu, 20 Aurdal, 21 Ulnes, 22 Bagn, 23 Al. Rows by `source_layer`: imageFootprintA (117), areaOfInterestA (26). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR683. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR683] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr683-analysis-extent.parquet` (GeoParquet), `emsr683-analysis-extent.pmtiles` (tiles, layer `emsr683-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (117), `areaOfInterestA` (26) |
| `product_type` | `DEL` (143) |
| `obj_type` | `Image Footprint` (60), `Not Analysed` (52), `<null>` (26), `Not Analysed - No data` (5) |
| `or_src_name` | `Pleiades-1A-1B` (35), `<null>` (26), `Pleiades Neo` (17), `ESRI World Imagery` (11) |

## Provenance

From the EMS Rapid Mapping API record of EMSR683 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file). Not mirrored (the backend answered an error): `EMSR683_AOI09_DEL_MONIT01_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr683/emsr683-analysis-extent/collection.json).
