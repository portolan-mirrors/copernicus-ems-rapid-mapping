# EMSR742 Storm in Latvia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR742](https://mapping.emergency.copernicus.eu/activations/EMSR742/), Storm in Latvia (Storm, Latvia; event 2024-07-28, activated 2024-07-29): 54 features from 1 product package(s), AOI 01 Jelgava. Rows by `damage_gra`: Possibly damaged (49), Damaged (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR742. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR742] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr742-transportation.parquet` (GeoParquet), `emsr742-transportation.pmtiles` (tiles, layer `emsr742-transportation`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `idid`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `idid`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (54) |
| `product_type` | `GRA` (54) |
| `notation` | `Not Applicable` (54) |
| `det_method` | `Photo-interpretation` (54) |
| `damage_gra` | `Possibly damaged` (49), `Damaged` (5) |
| `obj_type` | `211-Highways, Streets and Roads` (54) |
| `info` | `21122-Local Road` (38), `21124-Cart Track` (12), `21123-No Driveway` (4) |
| `dmg_src_name` | `GeoEye-1` (54) |
| `or_src_name` | `Open Street Map` (54) |

## Provenance

From the EMS Rapid Mapping API record of EMSR742 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr742/emsr742-transportation/collection.json).
