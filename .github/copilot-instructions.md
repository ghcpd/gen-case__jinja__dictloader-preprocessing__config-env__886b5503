# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/test_lexnparse.py::TestLexer::test_normalizing tests/test_loader.py::TestFileSystemLoader::test_uses_specified_encoding[iso-8859-1-\xe6\x96\x87\xe5\xad\x97\xe5\x8c\x96\xe3\x81\x91] tests/test_loader.py::TestFileSystemLoader::test_uses_specified_encoding[utf-8-\u6587\u5b57\u5316\u3051] tests/test_loader.py::TestModuleLoader::test_choice_loader tests/test_loader.py::TestModuleLoader::test_prefix_loader -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
