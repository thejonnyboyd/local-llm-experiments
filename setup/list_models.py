"""List available Foundry Local models to help pick one for experiments."""
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="pick-model"))
manager = FoundryLocalManager.instance

models = manager.catalog.list_models()
print(f"{len(models)} models available\n")

# Sort by alias for readability
for m in sorted(models, key=lambda x: x.alias):
    # Attributes vary by SDK version — print what's there
    parts = [f"{m.alias:<35}"]
    if hasattr(m, "id"):
        parts.append(f"id={m.id}")
    if hasattr(m, "size_bytes") and m.size_bytes:
        parts.append(f"size={m.size_bytes / 1e9:.2f}GB")
    if hasattr(m, "is_cached"):
        parts.append("[cached]" if m.is_cached else "")
    print("  ".join(parts))