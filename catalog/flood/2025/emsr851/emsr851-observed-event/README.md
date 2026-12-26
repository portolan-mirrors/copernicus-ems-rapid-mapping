# EMSR851 Flood in  Sri Lanka: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR851](https://mapping.emergency.copernicus.eu/activations/EMSR851/), Flood in  Sri Lanka (Flood, Sri Lanka; event 2025-11-30, activated 2025-12-01): 18,183 features from 23 product package(s), AOI 01 Colombo, 02 Kelani Ganga River, 03 Mahaveli Ganga River, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 13 Danowita, 15 Moragahakanda, 17 Saliyawewa, 18 Mannar, 19 Chemmalai, 20 Kaluwa Vaadi, 21 Mihintale. Rows by `source_layer`: floodDepthA (10,055), observedEventA (5,428), modelledEventA (2,196), and 1 more value (504 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR851. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR851] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr851-observed-event.parquet` (GeoParquet), `emsr851-observed-event.pmtiles` (tiles, layer `emsr851-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (10,055), `observedEventA` (5,428), `modelledEventA` (2,196), `maximumFloodExtentA` (504) |
| `product_type` | `DEL` (14,535), `GRA` (3,648) |
| `event_type` | `<null>` (10,055), `5-Flood` (8,110), `6-Mass Movement` (18) |
| `obj_desc` | `Estimated Flood Depth` (10,055), `Riverine flood` (7,816), `Coastal flood` (204), `Flash flood` (90) |
| `notation` | `<null>` (10,055), `Flooded area` (7,249), `Maximum flood extent` (504), `Flood trace` (357) |
| `det_method` | `Modelling` (12,755), `Semi-automatic extraction` (5,008), `Photo-interpretation` (420) |
| `dmg_src_name` | `Not Applicable` (12,755), `Legion` (1,480), `GeoEye-1` (1,007), `PlanetScope` (878) |
| `value` | `<null>` (8,128), `Below 0.50` (4,012), `0.50 to 1.00` (1,712), `1.00 to 2.00` (1,678) |

## Provenance

From the EMS Rapid Mapping API record of EMSR851 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-observed-event/collection.json).
