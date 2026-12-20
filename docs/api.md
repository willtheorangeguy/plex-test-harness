# API

The integration is a one-shot client. It reads the server API and writes `/client/result.json`. Run the [packaged check](getting-started.md) to exercise the interface.

## Server requests

The internal base URL is `http://127.0.0.1:32400`. The unclaimed runner uses shared loopback.

| Operation | Example from the baseline |
| --- | --- |
| `GET /identity` | Read the PMS version before setup. |
| `GET /library/sections` | Find Movies by name. |
| `POST /library/sections` | Register /media/Movies on first use. |
| `GET /library/sections/{key}/refresh` | Ask PMS to scan. |
| `GET /library/sections/{key}/all` | Read Video ratingKey and Media/Part file from XML. |

## Expected result

PMS issues a rating key for each clip. The exporter reads the first media part for each video and writes the basename under that key. A matching title alone cannot establish that the file reached the exporter. This example uses the IDs from the checked-in validation record.

```json
{
  "1": "Amber Orbit (2021).mp4",
  "2": "Silver Vale (2022).mp4"
}
```

Use the current [runner input](development.md) when writing an assertion. A successful HTTP response alone does not establish that the reference extension ran.
