# EMSR798 Earthquakes in Myanmar: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar; event 2025-03-28, activated 2025-03-28): 236,045 features from 81 product package(s), AOI 01 Taungpyon, 02 Kalamataung, 03 Min Kun, 04 Lamaing, 05 Madaya, 06 Sadaung, 07 Kyaukse, 08 Ywar Thit Gyi, 09 Okhnebin, 10 Yae Twin Gaung, 11 Meiktila, 12 Sinthay River, 13 Thazi, 14 Yamethin, 15 Pyinmana, 16 Taungoo, 17 Pyawbwe, 18 Sedawgyi, 19 Pai River, 25 Dekkhina Thiri, 26 Pobba Thiri, 29 Shein Ma Kar, 30 U Dein, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 34 Singu, 35 Minnywar, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 39 Doepinkone, 40 Nyaung Woon, 41 Hton Gyi, 42 Yentha, 43 Thaeinn, 44 NatGyiSin, 45 Saing Pyin Gyi, 46 Shwe Twin Kone, 47 Thabeikkyin, 48 BawGaLi, 49 Demoso, 50 HoKho, 51 KyatPyin, 52 Mabein, 53 Moe Bye, 54 Monglon, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing. Rows by `source_layer`: builtUpP (236,045). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr798-built-up.parquet` (GeoParquet), `emsr798-built-up.pmtiles` (tiles, layer `emsr798-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (236,045) |
| `product_type` | `REF` (213,348), `GRA` (22,697) |
| `notation` | `Building point` (236,045) |
| `det_method` | `Photo-interpretation` (211,721), `Not Applicable` (24,324) |
| `damage_gra` | `<null>` (213,348), `Possibly damaged` (17,756), `Damaged` (2,642), `Destroyed` (2,299) |
| `obj_type` | `11-Residential Buildings` (223,186), `12-Non-residential Buildings` (12,858), `995-Unclassified` (1) |
| `info` | `997-Not Applicable` (223,268), `127-Other non-residential buildings` (7,319), `1272-Buildings used as places of worship and for religious activities` (3,580), `1271-Non-residential farm buildings` (1,006) |
| `dmg_src_name` | `Not Applicable` (213,348), `Pleiades-1A-1B` (20,080), `GeoEye-1` (1,531), `Pleiades Neo` (806) |
| `or_src_name` | `Pleiades Neo` (148,447), `WorldView-2` (66,857), `SPOT-6-7` (7,710), `Pleiades-1A-1B` (7,216) |

## Provenance

From the EMS Rapid Mapping API record of EMSR798 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-built-up/collection.json).
