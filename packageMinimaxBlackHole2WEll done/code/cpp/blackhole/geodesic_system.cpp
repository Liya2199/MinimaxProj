#include "geodesic_system.h"

namespace blackhole {
namespace geodesic {

// GeodesicSystem基类的实现
GeodesicSystem::GeodesicSystem() = default;
GeodesicSystem::~GeodesicSystem() = default;

// SchwarzschildGeodesicSystem的实现
SchwarzschildGeodesicSystem::SchwarzschildGeodesicSystem(double mass, CoordinateType coord)
    : mass_(mass), coord_type_(coord) {
    if (mass_ <= 0) throw std::invalid_argument("质量必须为正");
}

// 这里可以实现其他方法的具体实现

} // namespace geodesic
} // namespace blackhole
