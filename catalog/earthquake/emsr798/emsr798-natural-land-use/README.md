# EMSR798 Earthquakes in Myanmar: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar): 2,614 features from 29 product package(s), AOI 29 Shein Ma Kar, 30 U Dein, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 34 Singu, 35 Minnywar, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 39 Doepinkone, 40 Nyaung Woon, 41 Hton Gyi, 42 Yentha, 43 Thaeinn, 44 NatGyiSin, 45 Saing Pyin Gyi, 46 Shwe Twin Kone, 47 Thabeikkyin, 48 BawGaLi, 49 Demoso, 50 HoKho, 51 KyatPyin, 52 Mabein, 53 Moe Bye, 54 Monglon, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing. Rows by `source_layer`: naturalLandUseA (2,614). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr798-natural-land-use.parquet` (GeoParquet), `emsr798-natural-land-use.pmtiles` (tiles, layer `emsr798-natural-land-use`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (2,614) |
| `product_type` | `REF` (2,614) |
| `notation` | `Not Applicable` (2,614) |
| `det_method` | `Not Applicable` (2,614) |
| `obj_type` | `3-Forests and Semi-natural Areas` (1,484), `998-Other` (579), `2-Agricultural Areas` (277), `4-Wetlands` (274) |
| `info` | `31-Forests` (662), `998-Other` (579), `311-Broad-leaved forest` (338), `32-Shrub and/or herbaceous vegetation association` (337) |
| `dmg_src_name` | `Not Applicable` (2,614) |
| `or_src_name` | `Copernicus Global Land Cover` (2,251), `GlobeLand30` (363) |

## Provenance

From the EMS Rapid Mapping API record of EMSR798 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR798_AOI29_REF_PRODUCT_v1.zip`: AOI 29, Reference, first product, version 1
- `EMSR798_AOI30_REF_PRODUCT_v2.zip`: AOI 30, Reference, first product, version 2
- `EMSR798_AOI31_REF_PRODUCT_v1.zip`: AOI 31, Reference, first product, version 1
- `EMSR798_AOI32_REF_PRODUCT_v1.zip`: AOI 32, Reference, first product, version 1
- `EMSR798_AOI33_REF_PRODUCT_v1.zip`: AOI 33, Reference, first product, version 1
- `EMSR798_AOI34_REF_PRODUCT_v1.zip`: AOI 34, Reference, first product, version 1
- `EMSR798_AOI35_REF_PRODUCT_v1.zip`: AOI 35, Reference, first product, version 1
- `EMSR798_AOI36_REF_PRODUCT_v1.zip`: AOI 36, Reference, first product, version 1
- `EMSR798_AOI37_REF_PRODUCT_v2.zip`: AOI 37, Reference, first product, version 2
- `EMSR798_AOI38_REF_PRODUCT_v1.zip`: AOI 38, Reference, first product, version 1
- `EMSR798_AOI39_REF_PRODUCT_v1.zip`: AOI 39, Reference, first product, version 1
- `EMSR798_AOI40_REF_PRODUCT_v1.zip`: AOI 40, Reference, first product, version 1
- `EMSR798_AOI41_REF_PRODUCT_v1.zip`: AOI 41, Reference, first product, version 1
- `EMSR798_AOI42_REF_PRODUCT_v1.zip`: AOI 42, Reference, first product, version 1
- `EMSR798_AOI43_REF_PRODUCT_v1.zip`: AOI 43, Reference, first product, version 1
- `EMSR798_AOI44_REF_PRODUCT_v2.zip`: AOI 44, Reference, first product, version 2
- `EMSR798_AOI45_REF_PRODUCT_v1.zip`: AOI 45, Reference, first product, version 1
- `EMSR798_AOI46_REF_PRODUCT_v1.zip`: AOI 46, Reference, first product, version 1
- `EMSR798_AOI47_REF_PRODUCT_v1.zip`: AOI 47, Reference, first product, version 1
- `EMSR798_AOI48_REF_PRODUCT_v1.zip`: AOI 48, Reference, first product, version 1
- `EMSR798_AOI49_REF_PRODUCT_v2.zip`: AOI 49, Reference, first product, version 2
- `EMSR798_AOI50_REF_PRODUCT_v1.zip`: AOI 50, Reference, first product, version 1
- `EMSR798_AOI51_REF_PRODUCT_v1.zip`: AOI 51, Reference, first product, version 1
- `EMSR798_AOI52_REF_PRODUCT_v2.zip`: AOI 52, Reference, first product, version 2
- `EMSR798_AOI53_REF_PRODUCT_v1.zip`: AOI 53, Reference, first product, version 1
- `EMSR798_AOI54_REF_PRODUCT_v1.zip`: AOI 54, Reference, first product, version 1
- `EMSR798_AOI55_REF_PRODUCT_v1.zip`: AOI 55, Reference, first product, version 1
- `EMSR798_AOI56_REF_PRODUCT_v1.zip`: AOI 56, Reference, first product, version 1
- `EMSR798_AOI57_REF_PRODUCT_v1.zip`: AOI 57, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-natural-land-use/collection.json).
