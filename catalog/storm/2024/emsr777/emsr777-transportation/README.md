# EMSR777 Tropical Storm Sara in Belize: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR777](https://mapping.emergency.copernicus.eu/activations/EMSR777/), Tropical Storm Sara in Belize (Storm, Belize): 59 features from 2 product package(s), AOI 02 San Ignacio, 03 Benque. Rows by `damage_gra`: Possibly damaged (56), Damaged (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR777. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR777] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr777-transportation.parquet` (GeoParquet), `emsr777-transportation.pmtiles` (tiles, layer `emsr777-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (59) |
| `product_type` | `GRA` (59) |
| `notation` | `Not Applicable` (59) |
| `det_method` | `Not Applicable` (45), `Photo-interpretation` (14) |
| `damage_gra` | `Possibly damaged` (56), `Damaged` (3) |
| `obj_type` | `211-Highways, Streets and Roads` (59) |
| `info` | `21122-Local Road` (38), `21123-No Driveway` (9), `21124-Cart Track` (5), `21120-Primary Road` (3) |
| `dmg_src_name` | `WorldView-3` (45), `GeoEye-1` (14) |
| `or_src_name` | `Open Street Map` (59) |

## Provenance

From the EMS Rapid Mapping API record of EMSR777 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR777_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR777_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-transportation/collection.json).
