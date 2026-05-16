from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="app-name"))
manager = FoundryLocalManager.instance

alias = "phi-3.5-mini"
model = manager.catalog.get_model(alias)

if not model.is_cached:
    print("Downloading...")
    model.download(progress_callback=lambda p: print(f" {p:.1f}%")).sleep(200)

if not model.is_loaded:
    print("Loading into memory...")
    model.load()

chat = model.get_chat_client()
response = chat.complete_chat([
    {"role": "user", "content": "In one sentence, explain the theory of relativity."}
])

print(response)

model.unload()