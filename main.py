class VersionControl:
    def __init__(self):
        self.versions = {}
        self.current_version = 0

    def save_version(self, code):
        self.versions[self.current_version] = code
        self.current_version += 1

    def get_version(self, version_number):
        return self.versions.get(version_number)

    def list_versions(self):
        return list(self.versions.keys())

    def update_version(self, version_number, new_code):
        if version_number in self.versions:
            self.versions[version_number] = new_code
        else:
            raise ValueError("Version not found")

    def delete_version(self, version_number):
        if version_number in self.versions:
            del self.versions[version_number]
        else:
            raise ValueError("Version not found")

version_control = VersionControl()
version_control.save_version("Kod 1")
version_control.save_version("Kod 2")
print(version_control.list_versions())
print(version_control.get_version(0))
print(version_control.get_version(1))
version_control.update_version(0, "Yangi kod 1")
print(version_control.get_version(0))
version_control.delete_version(1)
print(version_control.list_versions())