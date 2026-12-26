# EMSR798 Earthquakes in Myanmar: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar; event 2025-03-28, activated 2025-03-28): 33,768 features from 81 product package(s), AOI 01 Taungpyon, 02 Kalamataung, 03 Min Kun, 04 Lamaing, 05 Madaya, 06 Sadaung, 07 Kyaukse, 08 Ywar Thit Gyi, 09 Okhnebin, 10 Yae Twin Gaung, 11 Meiktila, 12 Sinthay River, 13 Thazi, 14 Yamethin, 15 Pyinmana, 16 Taungoo, 17 Pyawbwe, 18 Sedawgyi, 19 Pai River, 25 Dekkhina Thiri, 26 Pobba Thiri, 29 Shein Ma Kar, 30 U Dein, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 34 Singu, 35 Minnywar, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 39 Doepinkone, 40 Nyaung Woon, 41 Hton Gyi, 42 Yentha, 43 Thaeinn, 44 NatGyiSin, 45 Saing Pyin Gyi, 46 Shwe Twin Kone, 47 Thabeikkyin, 48 BawGaLi, 49 Demoso, 50 HoKho, 51 KyatPyin, 52 Mabein, 53 Moe Bye, 54 Monglon, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing. Rows by `damage_gra`: null on 8,790; No visible damage (21,238), Not Analysed (3,641), Possibly damaged (65), and 2 more values (34 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr798-transportation.parquet` (GeoParquet), `emsr798-transportation.pmtiles` (tiles, layer `emsr798-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (33,665), `transportationP` (103) |
| `product_type` | `GRA` (24,978), `REF` (8,790) |
| `notation` | `Not Applicable` (33,768) |
| `det_method` | `Photo-interpretation` (25,740), `Not Applicable` (8,028) |
| `damage_gra` | `No visible damage` (21,238), `<null>` (8,790), `Not Analysed` (3,641), `Possibly damaged` (65) |
| `obj_type` | `211-Highways, Streets and Roads` (33,281), `212-Railways` (332), `214-Bridges, Elevated Highways, Tunnels and Subways` (154), `213-Airfield` (1) |
| `info` | `21122-Local Road` (24,280), `21124-Cart Track` (6,522), `997-Not Applicable` (1,166), `21120-Primary Road` (391) |
| `dmg_src_name` | `Pleiades-1A-1B` (17,481), `Not Applicable` (8,843), `Pleiades Neo` (2,830), `GeoEye-1` (2,132) |
| `or_src_name` | `Open Street Map` (18,297), `Pleiades Neo` (10,709), `WorldView-2` (2,297), `Pleiades-1A-1B` (1,563) |

## Provenance

From the EMS Rapid Mapping API record of EMSR798 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-transportation/collection.json).
