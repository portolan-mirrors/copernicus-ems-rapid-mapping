# EMSR843 Flood in Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR843](https://mapping.emergency.copernicus.eu/activations/EMSR843/), Flood in Italy (Flood, Italy; event 2025-09-22, activated 2025-09-22): 834 features from 1 product package(s), AOI 02 Blevio. Rows by `damage_gra`: No visible damage (818), Damaged (7), Destroyed (6), and 1 more value (3 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR843. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR843] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr843-transportation.parquet` (GeoParquet), `emsr843-transportation.pmtiles` (tiles, layer `emsr843-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (834) |
| `product_type` | `GRA` (834) |
| `notation` | `Not Applicable` (834) |
| `det_method` | `Photo-interpretation` (834) |
| `damage_gra` | `No visible damage` (818), `Damaged` (7), `Destroyed` (6), `Possibly damaged` (3) |
| `obj_type` | `211-Highways, Streets and Roads` (833), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (1) |
| `info` | `21122-Local Road` (547), `21124-Cart Track` (188), `21121-Secondary Road` (47), `21120-Primary Road` (42) |
| `dmg_src_name` | `GeoEye-1` (834) |
| `or_src_name` | `Open Street Map` (834) |

## Provenance

From the EMS Rapid Mapping API record of EMSR843 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-transportation/collection.json).
