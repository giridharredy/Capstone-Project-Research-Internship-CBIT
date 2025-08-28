def test_imports():
    import importlib
    for mod in ["src.ocr", "src.ner", "src.pipeline"]:
        importlib.import_module(mod)
