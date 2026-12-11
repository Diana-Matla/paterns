from importlib import import_module


class ComponentFactory:
    def __init__(self, registry):
        self._registry = registry

    def create(self, name):
        if name not in self._registry:
            raise ValueError(f"Unknown component: {name}")
        spec = self._registry[name]
        module_name, class_name = spec["class"].rsplit(".", 1)
        component = getattr(import_module(module_name), class_name)
        return component(**spec.get("params", {}))
