#!/usr/bin/env python3
"""
Unify RainforestQA per-endpoint OpenAPI docs into single spec.

This script processes markdown files containing embedded OpenAPI JSON fragments
and merges them into a single unified OpenAPI specification with deduplicated
schemas referenced via $ref.

Usage:
    python unify-openapi.py /path/to/source/dir -o output.yaml
"""

import argparse
import json
import re
import sys
from pathlib import Path
from collections import defaultdict
from typing import Any

try:
    import yaml
except ImportError:
    print("Error: PyYAML is required. Install with: pip install pyyaml", file=sys.stderr)
    sys.exit(1)


class OpenAPIUnifier:
    """Merges multiple OpenAPI fragments into a single unified specification."""

    # Known overview files that contain supplementary documentation.
    # These are handled specially and incorporated into the OpenAPI spec.
    # If new overview files appear, the script will warn so we can update handling.
    KNOWN_OVERVIEW_FILES = {
        'authentication',      # -> securitySchemes description
        'deprecations',        # -> info.description (Deprecation Policy section)
        'pagination',          # -> info.description + components.headers
        'using-the-rainforest-api',  # -> securitySchemes description
    }

    # External documentation links for operations.
    # Maps path prefixes to externalDocs entries.
    # These link API operations to their conceptual documentation.
    # URLs use .md suffix for direct markdown access.
    OPERATION_EXTERNAL_DOCS = {
        '/1/callback': {
            'description': 'Webhook setup and usage guide',
            'url': 'https://help.rainforestqa.com/docs/using-webhooks.md'
        },
        '/1/connections': {
            'description': 'Rainforest Direct Connect guide',
            'url': 'https://help.rainforestqa.com/docs/using-rainforest-direct-connect.md'
        },
        '/1/runs': {
            'description': 'Running tests guide',
            'url': 'https://help.rainforestqa.com/docs/running-tests-from-the-cli.md'
        },
        '/1/run_groups': {
            'description': 'Run groups and schedules guide',
            'url': 'https://help.rainforestqa.com/docs/running-tests-using-schedules-and-run-groups.md'
        },
        '/1/environments': {
            'description': 'Environment configuration guide',
            'url': 'https://help.rainforestqa.com/docs/how-to-configure-a-testing-environment.md'
        },
        '/1/generators': {
            'description': 'Test data (tabular variables) guide',
            'url': 'https://help.rainforestqa.com/docs/dynamic-data.md'
        },
    }

    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.schemas: dict[str, dict[str, Any]] = {}  # ref_name -> schema
        self.schema_sources: dict[str, list[str]] = defaultdict(list)  # ref_name -> source files
        self.schema_conflicts: dict[str, list[dict]] = defaultdict(list)  # ref_name -> conflicting versions
        self.paths: dict[str, dict[str, Any]] = {}  # path -> {method -> operation}
        self.tags: dict[str, dict[str, Any]] = {}  # tag name -> tag object
        self.info: dict[str, Any] | None = None
        self.servers: list[dict[str, Any]] = []
        self.security: list[dict[str, Any]] = []
        self.security_schemes: dict[str, Any] = {}
        self.overview_docs: dict[str, str] = {}  # filename -> content
        self.unknown_overview_files: list[Path] = []  # unrecognized overview files

    def log(self, msg: str) -> None:
        """Print message if verbose mode enabled."""
        if self.verbose:
            print(msg, file=sys.stderr)

    def extract_json_from_markdown(self, content: str) -> str | None:
        """Extract JSON content from markdown code block."""
        # Match ```json ... ``` blocks
        pattern = r'```json\s*\n(.*?)\n```'
        match = re.search(pattern, content, re.DOTALL)
        if match:
            return match.group(1)

        # Also try plain ``` blocks that contain JSON
        pattern = r'```\s*\n(\{.*?\})\n```'
        match = re.search(pattern, content, re.DOTALL)
        if match:
            return match.group(1)

        return None

    def find_schemas_with_ref_name(self, obj: Any, path: str = "") -> list[tuple[str, dict, str]]:
        """
        Recursively find all objects with x-readme-ref-name.
        Returns list of (ref_name, schema_object, json_path).
        """
        results = []

        if isinstance(obj, dict):
            if 'x-readme-ref-name' in obj:
                ref_name = obj['x-readme-ref-name']
                results.append((ref_name, obj, path))

            for key, value in obj.items():
                results.extend(self.find_schemas_with_ref_name(value, f"{path}.{key}"))

        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                results.extend(self.find_schemas_with_ref_name(item, f"{path}[{i}]"))

        return results

    def schema_hash(self, schema: dict) -> str:
        """Create a hash of schema for comparison (excluding x-readme-ref-name)."""
        schema_copy = {k: v for k, v in schema.items() if k != 'x-readme-ref-name'}
        return json.dumps(schema_copy, sort_keys=True)

    def merge_schemas(self, existing: dict, new: dict, ref_name: str, source: str) -> dict:
        """
        Merge two schema definitions, keeping union of fields.
        Logs warnings for type conflicts.
        """
        merged = dict(existing)

        # Merge properties
        if 'properties' in new:
            if 'properties' not in merged:
                merged['properties'] = {}

            for prop_name, prop_schema in new['properties'].items():
                if prop_name not in merged['properties']:
                    merged['properties'][prop_name] = prop_schema
                else:
                    # Check for type conflicts
                    existing_type = merged['properties'][prop_name].get('type')
                    new_type = prop_schema.get('type')

                    if existing_type != new_type:
                        self.log(f"  Warning: Type conflict in {ref_name}.{prop_name}: "
                                f"{existing_type} vs {new_type} (from {source})")
                        # Prefer more specific types: integer > string
                        if new_type == 'integer' and existing_type == 'string':
                            merged['properties'][prop_name] = prop_schema

        # Merge required fields (union)
        if 'required' in new:
            existing_required = set(merged.get('required', []))
            new_required = set(new['required'])
            merged['required'] = sorted(existing_required | new_required)

        # Merge other fields (prefer existing)
        for key in new:
            if key not in merged and key != 'x-readme-ref-name':
                merged[key] = new[key]

        return merged

    def register_schema(self, ref_name: str, schema: dict, source: str) -> None:
        """Register or merge a schema definition."""
        self.schema_sources[ref_name].append(source)

        if ref_name not in self.schemas:
            self.schemas[ref_name] = schema
            self.log(f"  Registered schema: {ref_name}")
        else:
            # Check if schemas are identical
            existing_hash = self.schema_hash(self.schemas[ref_name])
            new_hash = self.schema_hash(schema)

            if existing_hash != new_hash:
                self.schema_conflicts[ref_name].append({
                    'source': source,
                    'schema': schema
                })
                # Merge the schemas
                self.schemas[ref_name] = self.merge_schemas(
                    self.schemas[ref_name], schema, ref_name, source
                )
                self.log(f"  Merged schema: {ref_name} (conflict from {source})")

    def replace_inline_schemas_with_refs(self, obj: Any) -> Any:
        """
        Recursively replace inline schemas that have x-readme-ref-name
        with $ref references.
        """
        if isinstance(obj, dict):
            # Check if this object should be replaced with a $ref
            if 'x-readme-ref-name' in obj:
                ref_name = obj['x-readme-ref-name']
                return {'$ref': f'#/components/schemas/{ref_name}'}

            # Recursively process children
            return {key: self.replace_inline_schemas_with_refs(value)
                    for key, value in obj.items()}

        elif isinstance(obj, list):
            return [self.replace_inline_schemas_with_refs(item) for item in obj]

        return obj

    def process_file(self, file_path: Path) -> bool:
        """Process a single markdown file containing an OpenAPI fragment."""
        self.log(f"Processing: {file_path}")

        try:
            content = file_path.read_text(encoding='utf-8')
        except Exception as e:
            self.log(f"  Error reading file: {e}")
            return False

        json_content = self.extract_json_from_markdown(content)
        if not json_content:
            self.log(f"  No JSON found in file")
            return False

        try:
            fragment = json.loads(json_content)
        except json.JSONDecodeError as e:
            self.log(f"  JSON parse error: {e}")
            return False

        # Extract metadata from first file
        if self.info is None and 'info' in fragment:
            self.info = fragment['info']

        if not self.servers and 'servers' in fragment:
            self.servers = fragment['servers']

        if not self.security and 'security' in fragment:
            self.security = fragment['security']

        if 'components' in fragment:
            if 'securitySchemes' in fragment['components']:
                self.security_schemes.update(fragment['components']['securitySchemes'])

        # Process tags
        if 'tags' in fragment:
            for tag in fragment['tags']:
                tag_name = tag.get('name')
                if tag_name and tag_name not in self.tags:
                    self.tags[tag_name] = tag

        # Find and register all schemas with x-readme-ref-name
        schemas_found = self.find_schemas_with_ref_name(fragment)
        for ref_name, schema, json_path in schemas_found:
            self.register_schema(ref_name, schema, str(file_path))

        # Process paths
        if 'paths' in fragment:
            for path, methods in fragment['paths'].items():
                if path not in self.paths:
                    self.paths[path] = {}

                for method, operation in methods.items():
                    if method in self.paths[path]:
                        self.log(f"  Warning: Duplicate {method.upper()} {path}")
                    self.paths[path][method] = operation

        return True

    def is_html_index_page(self, content: str) -> bool:
        """Check if content is an HTML index page (not real markdown documentation)."""
        stripped = content.strip()
        return stripped.startswith('<!DOCTYPE') or stripped.startswith('<html')

    def process_overview_file(self, file_path: Path) -> None:
        """Process an overview markdown file for supplementary documentation."""
        try:
            content = file_path.read_text(encoding='utf-8')
        except Exception as e:
            self.log(f"  Error reading overview file: {e}")
            return

        # Skip HTML files (these are index/navigation pages, not documentation)
        if self.is_html_index_page(content):
            return

        # This is a real markdown documentation file
        key = file_path.stem

        if key in self.KNOWN_OVERVIEW_FILES:
            # Known file - process it
            self.overview_docs[key] = content
            self.log(f"  Loaded overview doc: {key}")
        else:
            # Unknown overview file - track for warning
            self.unknown_overview_files.append(file_path)
            self.log(f"  Unknown overview file: {key}")

    def process_directory(self, source_dir: str) -> int:
        """Process all markdown files in directory."""
        source_path = Path(source_dir)
        if not source_path.exists():
            print(f"Error: Source directory not found: {source_dir}", file=sys.stderr)
            return 0

        # First, process overview files for supplementary docs
        overview_dir = source_path / 'overview'
        if overview_dir.exists():
            for md_file in sorted(overview_dir.glob('*.md')):
                self.process_overview_file(md_file)

        files_processed = 0
        md_files = sorted(source_path.rglob('*.md'))

        for md_file in md_files:
            if self.process_file(md_file):
                files_processed += 1

        return files_processed

    def clean_schemas_for_output(self) -> dict[str, dict]:
        """Prepare schemas for output, removing x-readme-ref-name."""
        cleaned = {}
        for ref_name, schema in self.schemas.items():
            # Remove x-readme-ref-name from the schema
            cleaned_schema = {k: v for k, v in schema.items() if k != 'x-readme-ref-name'}

            # Recursively replace nested inline schemas with $refs
            # but keep the top-level properties intact
            if 'properties' in cleaned_schema:
                cleaned_schema['properties'] = {
                    prop_name: self.replace_inline_schemas_with_refs(prop_schema)
                    for prop_name, prop_schema in cleaned_schema['properties'].items()
                }

            if 'items' in cleaned_schema:
                cleaned_schema['items'] = self.replace_inline_schemas_with_refs(cleaned_schema['items'])

            cleaned[ref_name] = cleaned_schema

        return cleaned

    def build_enhanced_description(self) -> str:
        """Build enhanced API description from overview docs."""
        parts = []

        # Base description
        base_desc = (self.info or {}).get('description', '')
        if base_desc:
            # Convert HTML to markdown-ish
            base_desc = base_desc.replace('<br/><br/>', '\n\n')
            base_desc = re.sub(r'<a href="([^"]+)">([^<]+)</a>', r'[\2](\1)', base_desc)
            parts.append(base_desc)

        # Add deprecation policy
        if 'deprecations' in self.overview_docs:
            content = self.overview_docs['deprecations']
            # Extract just the public API section
            lines = content.split('\n')
            deprecation_text = []
            in_public = False
            for line in lines:
                if '## Public API' in line:
                    in_public = True
                    continue
                if line.startswith('## ') and in_public:
                    break
                if in_public and line.strip():
                    deprecation_text.append(line)
            if deprecation_text:
                parts.append('\n## Deprecation Policy\n' + '\n'.join(deprecation_text))

        # Add pagination info
        if 'pagination' in self.overview_docs:
            parts.append(
                '\n## Pagination\n'
                'Paginated endpoints accept `page` (default: 1) and `page_size` parameters. '
                'Responses include headers: `X-Total-Pages`, `X-Current-Page`, `X-Per-Page`, `X-Total-Results`.'
            )

        return '\n'.join(parts)

    def build_security_scheme_description(self) -> str:
        """Build security scheme description from authentication docs."""
        desc = 'API key for authentication. '

        if 'authentication' in self.overview_docs:
            desc += 'Pass your API token in the `CLIENT_TOKEN` header for all authenticated requests. '

        if 'using-the-rainforest-api' in self.overview_docs:
            desc += (
                'Generate your API token on the [Integrations settings page]'
                '(https://app.rainforestqa.com/settings/integrations). '
                'Note: Rainforest does not store your API token and cannot recover it if lost.'
            )

        return desc

    def build_pagination_headers(self) -> dict[str, Any]:
        """Build reusable pagination header components."""
        return {
            'X-Total-Pages': {
                'description': 'Total number of pages',
                'schema': {'type': 'integer'}
            },
            'X-Current-Page': {
                'description': 'Current page number',
                'schema': {'type': 'integer'}
            },
            'X-Per-Page': {
                'description': 'Maximum number of results per page',
                'schema': {'type': 'integer'}
            },
            'X-Total-Results': {
                'description': 'Total number of results across all pages',
                'schema': {'type': 'integer'}
            }
        }

    def get_external_docs_for_path(self, path: str) -> dict[str, str] | None:
        """Get externalDocs for a path based on prefix matching."""
        for prefix, docs in self.OPERATION_EXTERNAL_DOCS.items():
            if path.startswith(prefix):
                return docs
        return None

    def build_unified_spec(self) -> dict[str, Any]:
        """Build the final unified OpenAPI specification."""
        # Replace inline schemas with $refs in paths, and add externalDocs
        paths_with_refs = {}
        for path, methods in self.paths.items():
            paths_with_refs[path] = {}
            external_docs = self.get_external_docs_for_path(path)
            for method, operation in methods.items():
                processed_op = self.replace_inline_schemas_with_refs(operation)
                # Add externalDocs if not already present and we have a mapping
                if external_docs and 'externalDocs' not in processed_op:
                    processed_op['externalDocs'] = external_docs
                paths_with_refs[path][method] = processed_op

        # Build enhanced info
        info = {
            'title': (self.info or {}).get('title', 'Rainforest API Documentation'),
            'description': self.build_enhanced_description(),
            'version': (self.info or {}).get('version', '1')
        }

        # Build enhanced security schemes
        security_schemes = dict(self.security_schemes) if self.security_schemes else {}
        if 'api_key' not in security_schemes:
            security_schemes['api_key'] = {
                'type': 'apiKey',
                'name': 'CLIENT_TOKEN',
                'in': 'header'
            }
        # Add description to security scheme
        security_schemes['api_key']['description'] = self.build_security_scheme_description()

        # Build components
        components: dict[str, Any] = {
            'schemas': dict(sorted(self.clean_schemas_for_output().items())),
            'securitySchemes': security_schemes
        }

        # Add pagination headers if we have pagination docs
        if 'pagination' in self.overview_docs:
            components['headers'] = self.build_pagination_headers()

        unified = {
            'openapi': '3.0.0',
            'info': info,
            'externalDocs': {
                'description': 'Rainforest QA Help Center',
                'url': 'https://help.rainforestqa.com/'
            },
            'servers': self.servers or [{'url': '//app.rainforestqa.com/api'}],
            'security': self.security or [{'api_key': []}],
            'tags': sorted(self.tags.values(), key=lambda t: t.get('name', '')),
            'paths': dict(sorted(paths_with_refs.items())),
            'components': components
        }

        return unified

    def write_output(self, output_path: str) -> None:
        """Write the unified specification to a YAML file."""
        unified = self.build_unified_spec()

        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, 'w', encoding='utf-8') as f:
            yaml.dump(unified, f, default_flow_style=False, sort_keys=False,
                     allow_unicode=True, width=120)

        print(f"Wrote unified spec to: {output_path}")

    def print_summary(self) -> None:
        """Print summary of processing results."""
        print(f"\nSummary:")
        print(f"  Paths: {len(self.paths)}")
        print(f"  Operations: {sum(len(m) for m in self.paths.values())}")
        print(f"  Schemas: {len(self.schemas)}")
        print(f"  Tags: {len(self.tags)}")
        print(f"  Overview docs: {len(self.overview_docs)}")

        if self.schema_conflicts:
            print(f"\nSchema conflicts ({len(self.schema_conflicts)}):")
            for ref_name, conflicts in sorted(self.schema_conflicts.items()):
                sources = [c['source'] for c in conflicts]
                print(f"  {ref_name}: {len(conflicts)} conflicts")
                if self.verbose:
                    for src in sources[:3]:
                        print(f"    - {src}")

        if self.unknown_overview_files:
            print(f"\n⚠️  WARNING: Found {len(self.unknown_overview_files)} unrecognized overview file(s):")
            for f in self.unknown_overview_files:
                print(f"  - {f}")
            print("  These files contain documentation that is NOT included in the output.")
            print("  Update KNOWN_OVERVIEW_FILES in the script to handle them.")


def main():
    parser = argparse.ArgumentParser(
        description='Unify RainforestQA per-endpoint OpenAPI docs into single spec.'
    )
    parser.add_argument(
        'source_dir',
        help='Directory containing per-endpoint markdown files'
    )
    parser.add_argument(
        '-o', '--output',
        default='openapi.yaml',
        help='Output file path (default: openapi.yaml)'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    args = parser.parse_args()

    unifier = OpenAPIUnifier(verbose=args.verbose)

    files_processed = unifier.process_directory(args.source_dir)

    if files_processed == 0:
        print("Error: No files were processed", file=sys.stderr)
        sys.exit(1)

    print(f"Processed {files_processed} files")

    unifier.write_output(args.output)
    unifier.print_summary()


if __name__ == '__main__':
    main()
