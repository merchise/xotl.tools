PYTHON_VERSION ?= 3.10

CARGO_HOME ?= $(HOME)/.cargo
PATH := $(HOME)/.rye/shims:$(HOME)/.local/bin:$(CARGO_HOME)/bin:$(PATH)

SHELL := /bin/bash
PYTHON_FILES := $(shell find src/$(PROJECT_NAME) -type f -name '*.py' -o -name '*.pyi')

UV_PYTHON_PREFERENCE ?= only-managed
UV ?= uv
ifdef INSIDE_EMACS
UV_RUN ?= uv run --color never
else
UV_RUN ?= uv run
endif
RUN ?= $(UV_RUN)


REQUIRED_UV_VERSION ?= 0.13.5

.PHONY: bootstrap
bootstrap:
	@INSTALLED_UV_VERSION=$$(uv --version 2>/dev/null | awk '{print $$2}' || echo "0.0.0"); \
    DETECTED_UV_VERSION=$$(printf '%s\n' "$(REQUIRED_UV_VERSION)" "$$INSTALLED_UV_VERSION" | sort -V | head -n1); \
	if [ "$$DETECTED_UV_VERSION" != "$(REQUIRED_UV_VERSION)" ]; then \
		uv self update $(REQUIRED_UV_VERSION) || curl -LsSf https://astral.sh/uv/$(REQUIRED_UV_VERSION)/install.sh | sh; \
	fi
	@echo $(PYTHON_VERSION) > .python-version


.PHONY: install sync
sync install: | bootstrap
	@$(UV) sync --frozen


.PHONY: lock
lock: | bootstrap
ifdef update_all
	@$(UV) lock -U
else
	@$(UV) lock
endif


.PHONY: update
update: | bootstrap
	@$(MAKE) lock update_all=1


.PHONY: build
build: sync
	@$(UV) build


# Local fallback for the CI release jobs ('build' and 'publish in pypi'), for when the tag pipeline
# fails after the tag is pushed and a second tag is not wanted.
#
# Credentials are uv's: UV_PUBLISH_TOKEN (or UV_PUBLISH_USERNAME and UV_PUBLISH_PASSWORD), the
# keyring, or a prompt.
RELEASE_VERSION := $(shell sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml | head -n1)
RELEASE_DISTS = dist/xotl_tools-$(RELEASE_VERSION).tar.gz dist/xotl_tools-$(RELEASE_VERSION)-*.whl
PYPI_CHECK_URL ?= https://pypi.org/simple/xotl-tools/

# The files that go into the distributions.  `publish` checks them against the release tag rather
# than requiring HEAD to be the tag, since the fix that makes publishing possible (say, to this
# Makefile) is usually committed after it.
DIST_INPUTS := src pyproject.toml README.rst LICENSE

# Refuses to publish unless the tree is clean and the distributions' inputs are exactly those of the
# tag named after the version in pyproject.toml, so what reaches PyPI is what was tagged.
# --check-url skips the files PyPI already has, so this also completes a partial upload.
.PHONY: publish
publish: | bootstrap
	@if [ -n "$$(git status --porcelain --untracked-files=no)" ]; then \
		echo "The working tree has uncommitted changes; refusing to publish" >&2; exit 1; \
	fi
	@if ! git rev-parse -q --verify "refs/tags/$(RELEASE_VERSION)" >/dev/null; then \
		echo "There is no tag $(RELEASE_VERSION) (the version in pyproject.toml); refusing to publish" >&2; \
		exit 1; \
	fi
	@if ! git diff --quiet "$(RELEASE_VERSION)" HEAD -- $(DIST_INPUTS); then \
		echo "The distributions' inputs differ from tag $(RELEASE_VERSION); refusing to publish:" >&2; \
		git diff --stat "$(RELEASE_VERSION)" HEAD -- $(DIST_INPUTS) >&2; \
		exit 1; \
	fi
	rm -f $(RELEASE_DISTS)
	$(UV) build
	$(UV) publish --check-url $(PYPI_CHECK_URL) $(RELEASE_DISTS)

.PHONY: format-python
format-python: sync
	@$(RUN) ruff check --fix src
	@$(RUN) ruff format src


.PHONY: format
format: format-python


.PHONY: lint
lint: sync
	@$(RUN) ruff check src
	@$(RUN) ruff format --check src


.PHONY: shell
shell: sync
	@$(RUN) ipython



pytest_paths ?= "src/tests/"
PYTEST_PATHS ?= $(pytest_paths)
HYPOTHESIS_PROFILE ?= dev
PYTEST_HYPOTHESIS_ARGS ?=
PYTEST_EXTRA_ARGS ?=
PYTEST_FAILURE_ARGS ?= --ff --maxfail 1
PYTEST_ARGS ?= -vv $(PYTEST_FAILURE_ARGS) $(PYTEST_EXTRA_ARGS) $(PYTEST_HYPOTHESIS_ARGS)
PYTEST_WORKERS ?= auto
PYTEST_MAXWORKERS ?= 4
PYTEST_COVERAGE_ARGS ?= --cov-config=pyproject.toml --cov=src/

.PHONY: test
test: sync
	@rm -f .coverage*
	@pytest_workers_args=""; \
    if [ -n "$(PYTEST_WORKERS)" ]; then \
       pytest_workers_args="-n $(PYTEST_WORKERS)"; \
       if [ -n "$(PYTEST_MAXWORKERS)" ]; then \
          pytest_workers_args="$$pytest_workers_args --maxprocesses=$(PYTEST_MAXWORKERS)"; \
       fi \
    fi; \
    $(RUN) pytest $(PYTEST_COVERAGE_ARGS) $$pytest_workers_args $(PYTEST_ARGS) $(PYTEST_PATHS)


.PHONY: doctest
doctest: sync
	@$(MAKE) SPHINXBUILD="$(RUN) sphinx-build" -C docs doctest


.PHONY: typecheck
typecheck: sync
	@$(RUN) zuban mypy --config-file mypy.ini src/xotl/tools


.PHONY: docs/build
docs/build: sync
	@$(MAKE) SPHINXBUILD="$(RUN) sphinx-build" -C docs html


DOC_SERVER_PORT ?= 6942

.PHONY: docs/browse
docs/browse: docs/build
	@$(RUN) python -m http.server  \
                   --directory $(PWD)/docs/build/html $(DOC_SERVER_PORT)



AUTO_RESTART := $(RUN) watchmedo auto-restart --directory docs --directory src --recursive --pattern '*.py' --pattern '*.rst' --

.PHONY: docs/serve
docs/serve:
	@$(AUTO_RESTART) $(MAKE) docs/browse
