# UnlimitedBD Publication Retry Policy

Created and owned by Shoukhin.

Compute conservative retry eligibility for an upload operation using explicit outcome evidence and provider cooldown deadlines.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "now": "2026-01-03T00:00:00Z",
  "last_attempt": "2026-01-01T00:00:00Z",
  "outcome": "rejected_before_creation",
  "min_delay_seconds": 86400,
  "provider_not_before": "2026-01-02T00:00:00Z",
  "authorization_valid": true
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Does not estimate platform limits, discover Retry-After, rotate accounts, submit requests or automatically execute retries. Supply verified deadlines and authorization.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#RetryPolicy #RateLimits #Idempotency #VideoPublishing #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
