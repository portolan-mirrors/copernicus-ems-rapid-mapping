# EMSR822 Wildfire in Bulgaria and Republic of Serbia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR822](https://mapping.emergency.copernicus.eu/activations/EMSR822/), Wildfire in Bulgaria and Republic of Serbia (Wildfire, Bulgaria; event 2025-07-26, activated 2025-07-26): 249 features from 1 product package(s), AOI 02 Strumiany. Rows by `damage_gra`: No visible damage (249). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR822. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR822] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr822-transportation.parquet` (GeoParquet), `emsr822-transportation.pmtiles` (tiles, layer `emsr822-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (249) |
| `product_type` | `GRA` (249) |
| `notation` | `Not Applicable` (249) |
| `det_method` | `Photo-interpretation` (249) |
| `damage_gra` | `No visible damage` (249) |
| `obj_type` | `211-Highways, Streets and Roads` (249) |
| `info` | `21124-Cart Track` (136), `21122-Local Road` (113) |
| `dmg_src_name` | `GeoEye-1` (249) |
| `or_src_name` | `Open Street Map` (249) |

## Provenance

From the EMS Rapid Mapping API record of EMSR822 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-transportation/collection.json).
