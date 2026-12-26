# EMSR718 Flood in Ireland: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR718](https://mapping.emergency.copernicus.eu/activations/EMSR718/), Flood in Ireland (Flood, Ireland): 1,805 features from 2 product package(s), AOI 02 Lough Funshinagh. Rows by `source_layer`: waterDepthA (1,224), waterExtentA (308), observedEventA (195), and 1 more values (78 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR718. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR718] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr718-observed-event.parquet` (GeoParquet), `emsr718-observed-event.pmtiles` (tiles, layer `emsr718-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (1,224), `waterExtentA` (308), `observedEventA` (195), `maximumWaterExtentA` (78) |
| `product_type` | `DEL` (1,805) |
| `event_type` | `<null>` (1,610), `5-Flood` (195) |
| `obj_desc` | `Water Depth` (1,224), `Water Extent` (308), `Riverine flood` (195), `Maximum Water Extent` (78) |
| `notation` | `<null>` (1,224), `Not Applicable` (386), `Flooded area` (195) |
| `det_method` | `Semi-automatic extraction` (1,805) |
| `dmg_src_name` | `Not Applicable` (1,610), `COSMO-SkyMed` (104), `PAZ-1` (91) |
| `value` | `<null>` (581), `0.50 - 1.00` (462), `1.00 - 2.00` (380), `0.15 - 0.50` (365) |

## Provenance

From the EMS Rapid Mapping API record of EMSR718 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR718_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR718_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr718/emsr718-observed-event/collection.json).
