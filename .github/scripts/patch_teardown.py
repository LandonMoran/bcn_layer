from pathlib import Path

p = Path("src/bcn_layer.cpp")
s = p.read_text()
old = '''std::unordered_map<void *, VkLayerInstanceDispatchTable> instanceDispatch;
std::unordered_map<void *, VkInstance> instanceMap;
std::unordered_map<void *, VkPhysicalDeviceFeatures> featuresMap;
std::unordered_map<void *, VkPhysicalDeviceProperties2> propertiesMap;
std::unordered_map<void *, VkPhysicalDeviceDriverProperties> driverPropertiesMap;
std::unordered_map<void *, std::shared_ptr<struct device>> deviceMap;

bool bcn_compute_auto = false;

std::mutex global_lock;'''
new = '''// These statics must outlive exit-time teardown. Other translation units can
// still call into the layer from their own static destructors (for example
// vkFreeCommandBuffers from a global Vulkan device), which runs after the static
// destructors here have already destroyed the lock and maps. Leak them so late
// calls never see a destroyed mutex or map.
std::unordered_map<void *, VkLayerInstanceDispatchTable> &instanceDispatch = *new std::unordered_map<void *, VkLayerInstanceDispatchTable>;
std::unordered_map<void *, VkInstance> &instanceMap = *new std::unordered_map<void *, VkInstance>;
std::unordered_map<void *, VkPhysicalDeviceFeatures> &featuresMap = *new std::unordered_map<void *, VkPhysicalDeviceFeatures>;
std::unordered_map<void *, VkPhysicalDeviceProperties2> &propertiesMap = *new std::unordered_map<void *, VkPhysicalDeviceProperties2>;
std::unordered_map<void *, VkPhysicalDeviceDriverProperties> &driverPropertiesMap = *new std::unordered_map<void *, VkPhysicalDeviceDriverProperties>;
std::unordered_map<void *, std::shared_ptr<struct device>> &deviceMap = *new std::unordered_map<void *, std::shared_ptr<struct device>>;

bool bcn_compute_auto = false;

std::mutex &global_lock = *new std::mutex;'''
assert old in s, "old block not found"
p.write_text(s.replace(old, new, 1))
print("patched")
