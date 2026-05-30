.DEFAULT_GOAL := help

.PHONY: help sample-gate fortifications ci

PYTHON ?= python3
SAMPLE_DIR ?= samples
ARTIFACT_DIR ?= artifacts/sample-gate

help: ## Show this help
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

sample-gate: ## Validate committed sample data and write review artifacts
	$(PYTHON) tools/sample_gate.py --sample-dir $(SAMPLE_DIR) --artifact-dir $(ARTIFACT_DIR)

fortifications: ## Run a small source-health check
	$(PYTHON) tools/fortifications.py

ci: sample-gate fortifications ## Shared local/GitHub/GitLab entry point

