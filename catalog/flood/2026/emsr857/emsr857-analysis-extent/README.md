# EMSR857 Flood in  Mozambique and South Africa: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR857](https://mapping.emergency.copernicus.eu/activations/EMSR857/), Flood in  Mozambique and South Africa (Flood, Mozambique, South Africa; event 2026-01-10, activated 2026-01-17): 184 features from 37 product package(s), AOI 01 Chibabel, 02 Massiguita, 03 Boane, 04 Bela Vista, 05 Chinhangane, 06 Palmeira, 07 Massangena, 08 Nova Mambone, 09 Villa Arriage, 10 Beira, 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam, 17 Senteeko Dam. Rows by `source_layer`: notAnalysedA (78), imageFootprintA (69), areaOfInterestA (37). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR857. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR857] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr857-analysis-extent.parquet` (GeoParquet), `emsr857-analysis-extent.pmtiles` (tiles, layer `emsr857-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (78), `imageFootprintA` (69), `areaOfInterestA` (37) |
| `product_type` | `GRA` (96), `DEL` (67), `FEP` (21) |
| `obj_type` | `Not Analysed` (78), `Image Footprint` (65), `<null>` (37), `Not Analysed - No data` (4) |
| `or_src_name` | `Pleiades Neo` (46), `<null>` (37), `WorldView-3` (30), `Sentinel-1` (17) |

## Provenance

From the EMS Rapid Mapping API record of EMSR857 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-analysis-extent/collection.json).
