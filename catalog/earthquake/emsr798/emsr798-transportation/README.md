# EMSR798 Earthquakes in Myanmar: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar): 33,768 features from 81 product package(s), AOI 01 Taungpyon, 02 Kalamataung, 03 Min Kun, 04 Lamaing, 05 Madaya, 06 Sadaung, 07 Kyaukse, 08 Ywar Thit Gyi, 09 Okhnebin, 10 Yae Twin Gaung, 11 Meiktila, 12 Sinthay River, 13 Thazi, 14 Yamethin, 15 Pyinmana, 16 Taungoo, 17 Pyawbwe, 18 Sedawgyi, 19 Pai River, 25 Dekkhina Thiri, 26 Pobba Thiri, 29 Shein Ma Kar, 30 U Dein, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 34 Singu, 35 Minnywar, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 39 Doepinkone, 40 Nyaung Woon, 41 Hton Gyi, 42 Yentha, 43 Thaeinn, 44 NatGyiSin, 45 Saing Pyin Gyi, 46 Shwe Twin Kone, 47 Thabeikkyin, 48 BawGaLi, 49 Demoso, 50 HoKho, 51 KyatPyin, 52 Mabein, 53 Moe Bye, 54 Monglon, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing. Rows by `damage_gra`: null on 8,790; No visible damage (21,238), Not Analysed (3,641), Possibly damaged (65), and 2 more values (34 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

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

- `EMSR798_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR798_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR798_AOI03_GRA_PRODUCT_v3.zip`: AOI 03, Grading, first product, version 3
- `EMSR798_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR798_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3
- `EMSR798_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR798_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR798_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR798_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR798_AOI10_GRA_PRODUCT_v2.zip`: AOI 10, Grading, first product, version 2
- `EMSR798_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR798_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR798_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR798_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR798_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR798_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR798_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR798_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR798_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR798_AOI25_GRA_PRODUCT_v2.zip`: AOI 25, Grading, first product, version 2
- `EMSR798_AOI26_GRA_PRODUCT_v2.zip`: AOI 26, Grading, first product, version 2
- `EMSR798_AOI29_REF_PRODUCT_v1.zip`: AOI 29, Reference, first product, version 1
- `EMSR798_AOI30_REF_PRODUCT_v2.zip`: AOI 30, Reference, first product, version 2
- `EMSR798_AOI31_GRA_MONIT01_v1.zip`: AOI 31, Grading, monitoring 1, version 1
- `EMSR798_AOI31_GRA_PRODUCT_v1.zip`: AOI 31, Grading, first product, version 1
- `EMSR798_AOI31_REF_PRODUCT_v1.zip`: AOI 31, Reference, first product, version 1
- `EMSR798_AOI32_GRA_PRODUCT_v1.zip`: AOI 32, Grading, first product, version 1
- `EMSR798_AOI32_REF_PRODUCT_v1.zip`: AOI 32, Reference, first product, version 1
- `EMSR798_AOI33_GRA_PRODUCT_v1.zip`: AOI 33, Grading, first product, version 1
- `EMSR798_AOI33_REF_PRODUCT_v1.zip`: AOI 33, Reference, first product, version 1
- `EMSR798_AOI34_GRA_PRODUCT_v1.zip`: AOI 34, Grading, first product, version 1
- `EMSR798_AOI34_REF_PRODUCT_v1.zip`: AOI 34, Reference, first product, version 1
- `EMSR798_AOI35_GRA_PRODUCT_v1.zip`: AOI 35, Grading, first product, version 1
- `EMSR798_AOI35_REF_PRODUCT_v1.zip`: AOI 35, Reference, first product, version 1
- `EMSR798_AOI36_GRA_PRODUCT_v1.zip`: AOI 36, Grading, first product, version 1
- `EMSR798_AOI36_REF_PRODUCT_v1.zip`: AOI 36, Reference, first product, version 1
- `EMSR798_AOI37_GRA_MONIT01_v1.zip`: AOI 37, Grading, monitoring 1, version 1
- `EMSR798_AOI37_GRA_PRODUCT_v1.zip`: AOI 37, Grading, first product, version 1
- `EMSR798_AOI37_REF_PRODUCT_v2.zip`: AOI 37, Reference, first product, version 2
- `EMSR798_AOI38_GRA_PRODUCT_v1.zip`: AOI 38, Grading, first product, version 1
- `EMSR798_AOI38_REF_PRODUCT_v1.zip`: AOI 38, Reference, first product, version 1
- `EMSR798_AOI39_GRA_MONIT01_v1.zip`: AOI 39, Grading, monitoring 1, version 1
- `EMSR798_AOI39_GRA_PRODUCT_v2.zip`: AOI 39, Grading, first product, version 2
- `EMSR798_AOI39_REF_PRODUCT_v1.zip`: AOI 39, Reference, first product, version 1
- `EMSR798_AOI40_GRA_MONIT01_v2.zip`: AOI 40, Grading, monitoring 1, version 2
- `EMSR798_AOI40_GRA_PRODUCT_v1.zip`: AOI 40, Grading, first product, version 1
- `EMSR798_AOI40_REF_PRODUCT_v1.zip`: AOI 40, Reference, first product, version 1
- `EMSR798_AOI41_REF_PRODUCT_v1.zip`: AOI 41, Reference, first product, version 1
- `EMSR798_AOI42_REF_PRODUCT_v1.zip`: AOI 42, Reference, first product, version 1
- `EMSR798_AOI43_GRA_PRODUCT_v1.zip`: AOI 43, Grading, first product, version 1
- `EMSR798_AOI43_REF_PRODUCT_v1.zip`: AOI 43, Reference, first product, version 1
- `EMSR798_AOI44_GRA_PRODUCT_v3.zip`: AOI 44, Grading, first product, version 3
- `EMSR798_AOI44_REF_PRODUCT_v2.zip`: AOI 44, Reference, first product, version 2
- `EMSR798_AOI45_GRA_MONIT01_v1.zip`: AOI 45, Grading, monitoring 1, version 1
- `EMSR798_AOI45_GRA_PRODUCT_v1.zip`: AOI 45, Grading, first product, version 1
- `EMSR798_AOI45_REF_PRODUCT_v1.zip`: AOI 45, Reference, first product, version 1
- `EMSR798_AOI46_GRA_MONIT01_v1.zip`: AOI 46, Grading, monitoring 1, version 1
- `EMSR798_AOI46_GRA_PRODUCT_v1.zip`: AOI 46, Grading, first product, version 1
- `EMSR798_AOI46_REF_PRODUCT_v1.zip`: AOI 46, Reference, first product, version 1
- `EMSR798_AOI47_GRA_PRODUCT_v1.zip`: AOI 47, Grading, first product, version 1
- `EMSR798_AOI47_REF_PRODUCT_v1.zip`: AOI 47, Reference, first product, version 1
- `EMSR798_AOI48_REF_PRODUCT_v1.zip`: AOI 48, Reference, first product, version 1
- `EMSR798_AOI49_GRA_PRODUCT_v1.zip`: AOI 49, Grading, first product, version 1
- `EMSR798_AOI49_REF_PRODUCT_v2.zip`: AOI 49, Reference, first product, version 2
- `EMSR798_AOI50_GRA_PRODUCT_v1.zip`: AOI 50, Grading, first product, version 1
- `EMSR798_AOI50_REF_PRODUCT_v1.zip`: AOI 50, Reference, first product, version 1
- `EMSR798_AOI51_GRA_PRODUCT_v1.zip`: AOI 51, Grading, first product, version 1
- `EMSR798_AOI51_REF_PRODUCT_v1.zip`: AOI 51, Reference, first product, version 1
- `EMSR798_AOI52_GRA_PRODUCT_v2.zip`: AOI 52, Grading, first product, version 2
- `EMSR798_AOI52_REF_PRODUCT_v2.zip`: AOI 52, Reference, first product, version 2
- `EMSR798_AOI53_GRA_PRODUCT_v1.zip`: AOI 53, Grading, first product, version 1
- `EMSR798_AOI53_REF_PRODUCT_v1.zip`: AOI 53, Reference, first product, version 1
- `EMSR798_AOI54_GRA_PRODUCT_v1.zip`: AOI 54, Grading, first product, version 1
- `EMSR798_AOI54_REF_PRODUCT_v1.zip`: AOI 54, Reference, first product, version 1
- `EMSR798_AOI55_GRA_PRODUCT_v2.zip`: AOI 55, Grading, first product, version 2
- `EMSR798_AOI55_REF_PRODUCT_v1.zip`: AOI 55, Reference, first product, version 1
- `EMSR798_AOI56_GRA_MONIT01_v1.zip`: AOI 56, Grading, monitoring 1, version 1
- `EMSR798_AOI56_GRA_PRODUCT_v1.zip`: AOI 56, Grading, first product, version 1
- `EMSR798_AOI56_REF_PRODUCT_v1.zip`: AOI 56, Reference, first product, version 1
- `EMSR798_AOI57_GRA_PRODUCT_v1.zip`: AOI 57, Grading, first product, version 1
- `EMSR798_AOI57_REF_PRODUCT_v1.zip`: AOI 57, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-transportation/collection.json).
