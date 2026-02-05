# Deprecations

## Public API

Any breaking changes or removals to endpoints, parameters, and responses documented here will be announced in advance. When making a request to a deprecated endpoint, or using a deprecated parameter, the API will respond with an `X-RF-Deprecation` header detailing what is being deprecated and when the change will take effect.

The Rainforest CLI (`>= v2.29.0`) will print any deprecation warnings to standard output.

## Private API

Any undocumented endpoints, parameters, and response fields are subject to change or be removed at any time.