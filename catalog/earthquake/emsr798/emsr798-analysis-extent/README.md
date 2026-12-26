# EMSR798 Earthquakes in Myanmar: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar; event 2025-03-28, activated 2025-03-28): 524 features from 82 product package(s), AOI 01 Taungpyon, 02 Kalamataung, 03 Min Kun, 04 Lamaing, 05 Madaya, 06 Sadaung, 07 Kyaukse, 08 Ywar Thit Gyi, 09 Okhnebin, 10 Yae Twin Gaung, 11 Meiktila, 12 Sinthay River, 13 Thazi, 14 Yamethin, 15 Pyinmana, 16 Taungoo, 17 Pyawbwe, 18 Sedawgyi, 19 Pai River, 25 Dekkhina Thiri, 26 Pobba Thiri, 28 Sinthay River Overview, 29 Shein Ma Kar, 30 U Dein, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 34 Singu, 35 Minnywar, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 39 Doepinkone, 40 Nyaung Woon, 41 Hton Gyi, 42 Yentha, 43 Thaeinn, 44 NatGyiSin, 45 Saing Pyin Gyi, 46 Shwe Twin Kone, 47 Thabeikkyin, 48 BawGaLi, 49 Demoso, 50 HoKho, 51 KyatPyin, 52 Mabein, 53 Moe Bye, 54 Monglon, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing. Rows by `source_layer`: notAnalysedA (259), imageFootprintA (183), areaOfInterestA (82). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr798-analysis-extent.parquet` (GeoParquet), `emsr798-analysis-extent.pmtiles` (tiles, layer `emsr798-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (259), `imageFootprintA` (183), `areaOfInterestA` (82) |
| `product_type` | `GRA` (457), `REF` (64), `DEL` (3) |
| `obj_type` | `Not Analysed` (272), `Image Footprint` (159), `<null>` (82), `Not Analysed - No data` (11) |
| `or_src_name` | `Pleiades-1A-1B` (218), `<null>` (82), `Pleiades Neo` (63), `WorldView-3` (59) |

## Provenance

From the EMS Rapid Mapping API record of EMSR798 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-analysis-extent/collection.json).
