# Security Policy

This is a public test-only repository.

Do not submit credentials, tokens, account identifiers, private trading data,
broker connectivity, production database details, or proprietary strategy code.

All test fixtures must be synthetic. No workflow in this repository may deploy,
apply migrations, invoke broker APIs, or execute trading workers.

If sensitive information is accidentally committed, treat it as exposed:
revoke or rotate the affected credential immediately and report the incident
privately to the repository owner. Removing a file from a later commit does
not make an exposed secret safe again.
