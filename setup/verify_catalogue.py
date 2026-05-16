from foundry_local_sdk import Configuration, FoundryLocalManager

config = Configuration(app_name="app-name")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

models = manager.catalog.list_models()
print(f"Models available: {len(models)}")
for m in models:
    print(f"   {m.alias}")