# EMSR680 Flood in Slovenia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR680](https://mapping.emergency.copernicus.eu/activations/EMSR680/), Flood in Slovenia (Flood, Slovenia; event 2023-08-04, activated 2023-08-04): 1,815 features from 14 product package(s), AOI 01 Kranj, 03 Zalec, 04 Murska, 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 10 Vucja, 11 Verzej, 12 Krapje, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje. Rows by `notation`: Flooded area (878), Flood trace (620), Not Applicable (317). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR680. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR680] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr680-observed-event.parquet` (GeoParquet), `emsr680-observed-event.pmtiles` (tiles, layer `emsr680-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,815) |
| `product_type` | `GRA` (1,165), `DEL` (633), `FEP` (17) |
| `event_type` | `5-Flood` (1,498), `6-Mass Movement` (317) |
| `obj_desc` | `Riverine flood` (1,498), `Landslide` (317) |
| `notation` | `Flooded area` (878), `Flood trace` (620), `Not Applicable` (317) |
| `det_method` | `Photo-interpretation` (1,158), `Semi-automatic extraction` (657) |
| `dmg_src_name` | `Sentinel-1` (650), `Aerial Imagery` (578), `Pleiades-1A-1B` (558), `WorldView-2` (18) |

## Provenance

From the EMS Rapid Mapping API record of EMSR680 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file). Not mirrored (the backend answered an error): `EMSR680_AOI08_DEL_PRODUCT_v1.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-observed-event/collection.json).
