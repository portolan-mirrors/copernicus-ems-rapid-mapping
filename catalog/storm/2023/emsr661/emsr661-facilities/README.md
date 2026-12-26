# EMSR661 Storm in Myanmar: facilities

The facilities layers (`facilitiesP`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR661](https://mapping.emergency.copernicus.eu/activations/EMSR661/), Storm in Myanmar (Storm, Myanmar): 8 features from 3 product package(s), AOI 01 Sittwe City, 03 Ponnagyun, 07 Myebon. Rows by `damage_gra`: Damaged (7), Possibly damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR661. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR661] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr661-facilities.parquet` (GeoParquet), `emsr661-facilities.pmtiles` (tiles, layer `emsr661-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesP` (5), `facilitiesA` (3) |
| `product_type` | `GRA` (8) |
| `notation` | `Not Applicable` (8) |
| `det_method` | `Photo-interpretation` (8) |
| `damage_gra` | `Damaged` (7), `Possibly damaged` (1) |
| `obj_type` | `24-Other Civil Engineering Works` (7), `215-Harbours, waterways, dams and other waterworks` (1) |
| `info` | `242-Other civil engineering works not elsewhere classified` (5), `2411-Sports grounds` (2), `2152-Dams` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (8) |
| `or_src_name` | `WorldView-3` (5), `Open Street Map` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR661 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`. The API gives the event time 2003-05-14 06:00 UTC, more than a year before the activation; the temporal extent starts at the activation time instead. The `event_time` column of the combined collections keeps the delivered value.

- `EMSR661_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR661_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR661_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-facilities/collection.json).
