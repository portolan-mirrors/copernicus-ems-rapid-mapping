# EMSR790 Storm in La Reunion, France: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR790](https://mapping.emergency.copernicus.eu/activations/EMSR790/), Storm in La Reunion, France (Storm, France): 4,067 features from 2 product package(s), AOI 02 Saint Denis, 03 Saint Benoit. Rows by `damage_gra`: No visible damage (4,063), Damaged (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR790. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR790] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr790-transportation.parquet` (GeoParquet), `emsr790-transportation.pmtiles` (tiles, layer `emsr790-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,067) |
| `product_type` | `GRA` (4,067) |
| `notation` | `Not Applicable` (4,067) |
| `det_method` | `Photo-interpretation` (4,067) |
| `damage_gra` | `No visible damage` (4,063), `Damaged` (4) |
| `obj_type` | `211-Highways, Streets and Roads` (3,972), `213-Airfield` (95) |
| `info` | `21122-Local Road` (2,103), `21120-Primary Road` (683), `21121-Secondary Road` (557), `21124-Cart Track` (400) |
| `dmg_src_name` | `WorldView-3` (4,067) |
| `or_src_name` | `Open Street Map` (4,067) |

## Provenance

From the EMS Rapid Mapping API record of EMSR790 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR790_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR790_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-transportation/collection.json).
