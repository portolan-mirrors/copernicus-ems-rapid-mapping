# EMSR708 Flood in Belgium: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `maximumWaterExtentA`, `waterExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR708](https://mapping.emergency.copernicus.eu/activations/EMSR708/), Flood in Belgium (Flood, Belgium): 245,170 features from 8 product package(s), AOI 01 Westhoek, 02 Kachtem, 03 Moorsele Wevelgem. Rows by `source_layer`: waterDepthA (236,373), maximumWaterExtentA (3,776), waterExtentA (3,615), and 1 more values (1,406 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR708. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR708] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr708-observed-event.parquet` (GeoParquet), `emsr708-observed-event.pmtiles` (tiles, layer `emsr708-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (236,373), `maximumWaterExtentA` (3,776), `waterExtentA` (3,615), `observedEventA` (1,406) |
| `product_type` | `DEL` (245,170) |
| `event_type` | `<null>` (243,764), `5-Flood` (1,406) |
| `obj_desc` | `Water Depth` (236,373), `Maximum Water Extent` (3,776), `Water Extent` (3,615), `Riverine flood` (1,406) |
| `notation` | `<null>` (236,373), `Not Applicable` (7,391), `Flooded area` (1,406) |
| `det_method` | `Semi-automatic extraction` (245,170) |
| `dmg_src_name` | `Not Applicable` (243,764), `COSMO-SkyMed` (571), `PAZ-1` (508), `Sentinel-1` (327) |
| `value` | `0.50 - 1.00` (103,398), `0.15 - 0.50` (80,397), `1.00 - 2.00` (50,183), `<null>` (8,797) |

## Provenance

From the EMS Rapid Mapping API record of EMSR708 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR708_AOI01_DEL_MONIT01_v3.zip`: AOI 01, Delineation, monitoring 1, version 3
- `EMSR708_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR708_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR708_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3
- `EMSR708_AOI02_DEL_MONIT01_v3.zip`: AOI 02, Delineation, monitoring 1, version 3
- `EMSR708_AOI03_DEL_MONIT01_v3.zip`: AOI 03, Delineation, monitoring 1, version 3
- `EMSR708_AOI03_DEL_MONIT02_v3.zip`: AOI 03, Delineation, monitoring 2, version 3
- `EMSR708_AOI03_DEL_PRODUCT_v3.zip`: AOI 03, Delineation, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr708/emsr708-observed-event/collection.json).
