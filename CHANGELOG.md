# Changelog

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

# CHANGELOG

## [0.1.0] - 2026-12-24
### Fixed
- IndexError bug: PreContentFilterStage now gracefully handles empty `resp_messages` list
  - Previously: `bot_message=query.resp_messages[-1]` crashed with `IndexError: list index out of range`
  - Fixed: Added guard `if query.resp_messages:` before accessing last element

### Added
- `src/pipeline/pipelinemgr.py` - Pipeline manager with safe message access
- `tests/test_pipelinemgr.py` - 4 tests covering empty, normal, None, and single-message cases

### Roadmap
- Dify knowledge base cache integration
- QQ bot user gender label feature  
- Plugin system for external tools
- Performance optimizations

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
