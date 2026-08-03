# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial public repository structure
- Professional documentation and guides
- Contributing guidelines
- Development tooling setup
- Flask and Django sample applications with dashboard-style interfaces
- Dark/light theme toggle support for the sample apps
- Recent records tables, metrics cards, and richer UI sections

### Changed
- Reorganized repository structure for open source
- Moved examples, benchmarks, and tests outside main package
- Improved public API in `tvesa/__init__.py`
- Consolidated documentation under the Docs folder and refreshed the UI guide

### Fixed
- Theme switching now updates the full shell, cards, pills, and inputs consistently in both sample apps

### Deprecated
- Devtools inspector (moved to experimental)
- Server websocket integration (moved to experimental)

### Fixed
- Consolidated runtime JavaScript files
- Cleaned up __pycache__ directories

### Security
- Enhanced HTML escaping utilities
- Improved script injection prevention

## [0.1.0] - 2025-05-15

### Added
- Initial async SSR engine implementation
- Component architecture with base Component class
- Node-based rendering system (Node, TextNode, Fragment)
- Streaming HTML response support
- Async/await support throughout
- Component context API
- Error boundary support
- Suspense/async boundary support
- Reactive signals for state management
- FastAPI adapter with streaming responses
- Flask adapter with sync/async support
- Django StreamingHttpResponse adapter
- ASGI-compliant adapter
- Hydration support with client-side registry
- JSON props serialization for hydration
- HTML tag helpers and utilities
- XSS protection through HTML escaping
- Asset registry for CSS/JS management
- Component caching for performance
- Comprehensive test suite
- Benchmark comparisons with Jinja2
- Example applications for FastAPI, Flask, Django

### Known Issues
- Diff engine is experimental and not production-ready
- WebSocket runtime integration is experimental
- Type hints could be more comprehensive
- Limited documentation for advanced features

## Future Versions

### Planned for 0.2.0
- [ ] Enhanced type hints with Pydantic
- [ ] Built-in caching strategies (LRU, TTL)
- [ ] Streaming optimization for large responses
- [ ] Performance profiling tools
- [ ] More framework adapters (Starlette, Quart)

### Planned for 0.3.0
- [ ] Advanced component memoization
- [ ] Incremental static regeneration (ISR)
- [ ] Automated performance monitoring
- [ ] Extended example applications
- [ ] API stability guarantees

### Under Consideration
- [ ] CSS-in-JS support
- [ ] GraphQL integration
- [ ] WebSocket real-time updates
- [ ] Server-side caching strategies
- [ ] Distributed rendering support

## Migration Guides

### From 0.0.x to 0.1.0

**Breaking Changes:**
- Repository structure reorganized
- Some experimental features moved to `tvesa/experimental/`
- Public API changed in `tvesa/__init__.py`

**Migration:**
```python
# Old
from tvesa.core.component import Component
from tvesa.core.renderer import render

# New  
from tvesa import Component, render
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for information about contributing changes.

## Versioning

Tvesa follows Semantic Versioning:
- **MAJOR**: Breaking API changes
- **MINOR**: New features, backward compatible
- **PATCH**: Bug fixes

Current status: Early Development (0.x versions)

## Deprecated Features

### Version 0.1.0
- `devtools`: Moved to `tvesa/experimental/devtools` (use for debugging only)
- `server.websocket`: Moved to `tvesa/experimental/server` (not production-ready)
- `diff_engine`: Moved to experimental classification (incomplete)

These features are still available but not recommended for production use. They will be officially removed in version 1.0.0 or merged into core after stabilization.

## Release Schedule

- **0.1.0**: Initial release (May 2025)
- **0.2.0**: Target Q3 2025
- **1.0.0**: Target Q4 2025

See [GitHub Releases](https://github.com/yourusername/tvesa/releases) for detailed release notes.
