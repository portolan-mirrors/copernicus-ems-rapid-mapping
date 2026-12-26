# EMSR857 Flood in  Mozambique and South Africa: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR857](https://mapping.emergency.copernicus.eu/activations/EMSR857/), Flood in  Mozambique and South Africa (Flood, Mozambique, South Africa; event 2026-01-10, activated 2026-01-17): 193,810 features from 37 product package(s), AOI 01 Chibabel, 02 Massiguita, 03 Boane, 04 Bela Vista, 05 Chinhangane, 06 Palmeira, 07 Massangena, 08 Nova Mambone, 09 Villa Arriage, 10 Beira, 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam, 17 Senteeko Dam. Rows by `source_layer`: floodDepthA (131,431), observedEventA (29,889), modelledEventA (22,924), and 2 more values (9,566 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR857. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR857] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr857-observed-event.parquet` (GeoParquet), `emsr857-observed-event.pmtiles` (tiles, layer `emsr857-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (131,431), `observedEventA` (29,889), `modelledEventA` (22,924), `maximumFloodExtentA` (9,565) |
| `product_type` | `DEL` (184,646), `FEP` (8,161), `GRA` (1,003) |
| `event_type` | `<null>` (131,431), `5-Flood` (62,379) |
| `obj_desc` | `Estimated Flood Depth` (131,431), `Riverine flood` (57,773), `Flash flood` (4,606) |
| `notation` | `<null>` (131,431), `Flooded area` (52,547), `Maximum flood extent` (9,565), `Flood trace` (266) |
| `det_method` | `Modelling` (163,920), `Semi-automatic extraction` (29,841), `Photo-interpretation` (49) |
| `dmg_src_name` | `Not Applicable` (163,920), `Sentinel-1` (12,880), `COSMO-SkyMed Second Generation` (9,158), `ICEYE` (4,458) |
| `value` | `<null>` (62,379), `Below 0.50` (35,484), `2.00 to 4.00` (27,844), `0.50 to 1.00` (26,240) |

## Provenance

From the EMS Rapid Mapping API record of EMSR857 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-observed-event/collection.json).
