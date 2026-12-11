class RegistryEmulator:
    def __init__(self):
        self.registry = {"HKCU": {}, "HKLM": {}}

    def set_value(self, branch, key_path, value_name, value):
        keys = self.list_branch(branch)
        values = keys.setdefault(key_path, {})
        values[value_name] = value

    def get_value(self, branch, key_path, value_name):
        return self.registry.get(branch, {}).get(key_path, {}).get(value_name)

    def delete_value(self, branch, key_path, value_name):
        values = self.registry.get(branch, {}).get(key_path, {})
        if value_name not in values:
            return False
        del values[value_name]
        return True

    def delete_key(self, branch, key_path):
        keys = self.registry.get(branch, {})
        if key_path not in keys:
            return False
        del keys[key_path]
        return True

    def list_branch(self, branch):
        if branch not in self.registry:
            raise ValueError("Неизвестная ветка реестра (только HKCU или HKLM)")
        return self.registry[branch]
