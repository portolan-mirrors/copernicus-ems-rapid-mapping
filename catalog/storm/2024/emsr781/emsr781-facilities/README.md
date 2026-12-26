# EMSR781 Tropical Cyclone CHIDO in Mozambique: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR781](https://mapping.emergency.copernicus.eu/activations/EMSR781/), Tropical Cyclone CHIDO in Mozambique (Storm, Mozambique): 2 features from 2 product package(s), AOI 05 Mecufi, 06 Chiure. Rows by `damage_gra`: Damaged (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR781. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR781] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr781-facilities.parquet` (GeoParquet), `emsr781-facilities.pmtiles` (tiles, layer `emsr781-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (2) |
| `product_type` | `GRA` (2) |
| `notation` | `Not Applicable` (2) |
| `det_method` | `Photo-interpretation` (1), `Not Applicable` (1) |
| `damage_gra` | `Damaged` (2) |
| `obj_type` | `24-Other Civil Engineering Works` (2) |
| `info` | `2411-Sports grounds` (2) |
| `dmg_src_name` | `GeoEye-1` (1), `Pleiades Neo` (1) |
| `or_src_name` | `Open Street Map` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR781 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR781_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR781_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-facilities/collection.json).
