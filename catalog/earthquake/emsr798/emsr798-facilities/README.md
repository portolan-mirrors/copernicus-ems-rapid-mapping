# EMSR798 Earthquakes in Myanmar: facilities

The facilities layers (`facilitiesL`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar): 70 features from 20 product package(s), AOI 12 Sinthay River, 17 Pyawbwe, 25 Dekkhina Thiri, 29 Shein Ma Kar, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 42 Yentha, 46 Shwe Twin Kone, 49 Demoso, 50 HoKho, 51 KyatPyin, 53 Moe Bye, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing. Rows by `source_layer`: facilitiesL (45), facilitiesA (25). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr798-facilities.parquet` (GeoParquet), `emsr798-facilities.pmtiles` (tiles, layer `emsr798-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (45), `facilitiesA` (25) |
| `product_type` | `REF` (64), `GRA` (6) |
| `notation` | `Not Applicable` (70) |
| `det_method` | `Not Applicable` (61), `Photo-interpretation` (9) |
| `damage_gra` | `<null>` (64), `Damaged` (3), `Possibly damaged` (3) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (44), `24-Other Civil Engineering Works` (19), `215-Harbours, waterways, dams and other waterworks` (6), `23-Complex Constructions on Industrial Sites` (1) |
| `info` | `2214-Long-distance electricity lines` (43), `2411-Sports grounds` (13), `2152-Dams` (6), `2412-Other sport and recreation constructions` (5) |
| `dmg_src_name` | `Not Applicable` (64), `Pleiades-1A-1B` (6) |
| `or_src_name` | `Open Street Map` (63), `Pleiades Neo` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR798 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR798_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR798_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR798_AOI25_GRA_PRODUCT_v2.zip`: AOI 25, Grading, first product, version 2
- `EMSR798_AOI29_REF_PRODUCT_v1.zip`: AOI 29, Reference, first product, version 1
- `EMSR798_AOI31_REF_PRODUCT_v1.zip`: AOI 31, Reference, first product, version 1
- `EMSR798_AOI32_REF_PRODUCT_v1.zip`: AOI 32, Reference, first product, version 1
- `EMSR798_AOI33_REF_PRODUCT_v1.zip`: AOI 33, Reference, first product, version 1
- `EMSR798_AOI36_REF_PRODUCT_v1.zip`: AOI 36, Reference, first product, version 1
- `EMSR798_AOI37_REF_PRODUCT_v2.zip`: AOI 37, Reference, first product, version 2
- `EMSR798_AOI38_REF_PRODUCT_v1.zip`: AOI 38, Reference, first product, version 1
- `EMSR798_AOI42_REF_PRODUCT_v1.zip`: AOI 42, Reference, first product, version 1
- `EMSR798_AOI46_REF_PRODUCT_v1.zip`: AOI 46, Reference, first product, version 1
- `EMSR798_AOI49_REF_PRODUCT_v2.zip`: AOI 49, Reference, first product, version 2
- `EMSR798_AOI50_REF_PRODUCT_v1.zip`: AOI 50, Reference, first product, version 1
- `EMSR798_AOI51_GRA_PRODUCT_v1.zip`: AOI 51, Grading, first product, version 1
- `EMSR798_AOI51_REF_PRODUCT_v1.zip`: AOI 51, Reference, first product, version 1
- `EMSR798_AOI53_REF_PRODUCT_v1.zip`: AOI 53, Reference, first product, version 1
- `EMSR798_AOI55_REF_PRODUCT_v1.zip`: AOI 55, Reference, first product, version 1
- `EMSR798_AOI56_REF_PRODUCT_v1.zip`: AOI 56, Reference, first product, version 1
- `EMSR798_AOI57_REF_PRODUCT_v1.zip`: AOI 57, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-facilities/collection.json).
