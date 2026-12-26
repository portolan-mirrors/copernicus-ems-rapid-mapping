# EMSR872 Tropical Cyclone Sinlaku in Micronesia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR872](https://mapping.emergency.copernicus.eu/activations/EMSR872/), Tropical Cyclone Sinlaku in Micronesia (Storm, Micronesia; event 2026-04-08, activated 2026-04-21): 394 features from 9 product package(s), AOI 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan. Rows by `damage_gra`: No visible damage (366), Not Analysed (15), Possibly damaged (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR872. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR872] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr872-transportation.parquet` (GeoParquet), `emsr872-transportation.pmtiles` (tiles, layer `emsr872-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (394) |
| `product_type` | `GRA` (394) |
| `notation` | `Not Applicable` (394) |
| `det_method` | `Photo-interpretation` (394) |
| `damage_gra` | `No visible damage` (366), `Not Analysed` (15), `Possibly damaged` (13) |
| `obj_type` | `211-Highways, Streets and Roads` (391), `213-Airfield` (3) |
| `info` | `21122-Local Road` (301), `21124-Cart Track` (86), `21120-Primary Road` (4), `2130-Airfield runways` (3) |
| `dmg_src_name` | `WorldView-3` (354), `WorldView-2` (39), `Legion` (1) |
| `or_src_name` | `Open Street Map` (394) |

## Provenance

From the EMS Rapid Mapping API record of EMSR872 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-transportation/collection.json).
