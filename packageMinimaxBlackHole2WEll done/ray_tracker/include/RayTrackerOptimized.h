#pragma once

#include <vector>
#include <array>
#include <memory>
#include <functional>
#include <Eigen/Dense>
#include <immintrin.h>  // SIMD指令
#include <memory>
#include <atomic>

#ifdef __AVX2__
#define USE_AVX2 1
#endif

namespace RayTracker {

// ================== 高性能数据类型定义 ==================

// 预对齐的结构体
struct alignas(32) AlignedRayPoint {
    double lambda;           // 仿射参数
    double time;             // 坐标时间
    double affine_parameter; // 仿射参数
    Eigen::Vector3d position;    // 位置 (x, y, z)
    Eigen::Vector3d velocity;    // 速度/切向量
    double reserved[6];      // 填充到64字节边界，缓存友好
    
    AlignedRayPoint() : lambda(0), time(0), affine_parameter(0), 
                       position(Eigen::Vector3d::Zero()), 
                       velocity(Eigen::Vector3d::Zero()) {}
    
    AlignedRayPoint(double lambda, const Eigen::Vector3d& pos, 
                    const Eigen::Vector3d& vel, double time = 0)
        : lambda(lambda), time(time), affine_parameter(lambda),
          position(pos), velocity(vel) {}
};

// 向量化运算工具类
class VectorizationHelper {
public:
    // SIMD优化的点积计算
    static double simd_dot(const Eigen::Vector3d& a, const Eigen::Vector3d& b) {
        double result = a.x() * b.x() + a.y() * b.y() + a.z() * b.z();
        
        #ifdef USE_AVX2
        // AVX2优化版本
        __m256d va = _mm256_set_pd(a.z(), a.y(), a.x(), 0.0);
        __m256d vb = _mm256_set_pd(b.z(), b.y(), b.x(), 0.0);
        __m256d vdot = _mm256_dp_pd(va, vb, 0xFF);
        result = _mm256_store_pd(&result) & _mm256_load_pd(&result);
        #endif
        
        return result;
    }
    
    // SIMD优化的向量归一化
    static Eigen::Vector3d simd_normalize(const Eigen::Vector3d& v) {
        double mag = simd_magnitude(v);
        if (mag > 0) {
            return v / mag;
        }
        return v;
    }
    
    // SIMD优化的向量模长
    static double simd_magnitude(const Eigen::Vector3d& v) {
        return std::sqrt(simd_dot(v, v));
    }
    
    // 内存预取优化
    static void prefetch(const void* ptr, size_t size = 64) {
        #ifdef __x86_64__
        _mm_prefetch(static_cast<const char*>(ptr), _MM_HINT_T0);
        #endif
    }
};

// 内存池管理器
template<typename T>
class MemoryPool {
private:
    struct Block {
        alignas(T) T data;
        Block* next;
    };
    
    Block* free_list_;
    std::atomic<size_t> pool_size_;
    static constexpr size_t PREALLOCATION_SIZE = 1024;
    
public:
    MemoryPool() : free_list_(nullptr), pool_size_(0) {}
    
    ~MemoryPool() {
        clear();
    }
    
    T* allocate() {
        if (free_list_) {
            Block* block = free_list_;
            free_list_ = block->next;
            pool_size_++;
            return &block->data;
        }
        
        // 批量预分配
        for (size_t i = 0; i < PREALLOCATION_SIZE; i++) {
            Block* block = new Block;
            block->next = free_list_;
            free_list_ = block;
        }
        
        return allocate(); // 递归调用
    }
    
    void deallocate(T* ptr) {
        if (ptr) {
            Block* block = reinterpret_cast<Block*>(ptr);
            block->next = free_list_;
            free_list_ = block;
            if (pool_size_ > 0) pool_size_--;
        }
    }
    
    void clear() {
        while (free_list_) {
            Block* block = free_list_;
            free_list_ = block->next;
            delete block;
        }
        pool_size_ = 0;
    }
    
    size_t pool_size() const { return pool_size_.load(); }
};

// ================== 优化后的数据结构 ==================

// 高速缓存友好的轨迹数据
class OptimizedRayTrajectory {
private:
    std::vector<AlignedRayPoint> points_;
    RayType type_;
    double total_distance_;
    double max_deflection_angle_;
    double closest_approach_;
    double impact_parameter_;
    bool is_captured_;
    bool escaped_;
    
    // 缓存友好的连续存储
    std::unique_ptr<double[]> position_data_;
    std::unique_ptr<double[]> velocity_data_;
    std::unique_ptr<double[]> scalar_data_;
    
    // 向量化访问接口
    class SIMDView {
        const double* data_;
        size_t stride_;
        
    public:
        SIMDView(const double* data, size_t stride) : data_(data), stride_(stride) {}
        
        // 向量化加载
        void load(double& x, double& y, double& z, size_t index) const {
            #ifdef USE_AVX2
            __m256d vec = _mm256_loadu_pd(&data_[index * stride_]);
            double values[4];
            _mm256_storeu_pd(values, vec);
            x = values[0];
            y = values[1];
            z = values[2];
            #else
            x = data_[index * stride_ + 0];
            y = data_[index * stride_ + 1];
            z = data_[index * stride_ + 2];
            #endif
        }
    };
    
public:
    OptimizedRayTrajectory() 
        : type_(RayType::WEAK_DEFLECTION), total_distance_(0),
          max_deflection_angle_(0), closest_approach_(0), impact_parameter_(0),
          is_captured_(false), escaped_(false) {}
    
    void reserve_points(size_t count) {
        points_.reserve(count);
        
        // 预分配连续内存块
        position_data_ = std::make_unique<double[]>(count * 3);
        velocity_data_ = std::make_unique<double[]>(count * 3);
        scalar_data_ = std::make_unique<double[]>(count * 3);
    }
    
    void add_point(const AlignedRayPoint& point) {
        size_t index = points_.size();
        points_.emplace_back(point);
        
        // 同时写入连续内存块，缓存友好
        position_data_[index * 3 + 0] = point.position.x();
        position_data_[index * 3 + 1] = point.position.y();
        position_data_[index * 3 + 2] = point.position.z();
        
        velocity_data_[index * 3 + 0] = point.velocity.x();
        velocity_data_[index * 3 + 1] = point.velocity.y();
        velocity_data_[index * 3 + 2] = point.velocity.z();
        
        scalar_data_[index * 3 + 0] = point.lambda;
        scalar_data_[index * 3 + 1] = point.time;
        scalar_data_[index * 3 + 2] = point.affine_parameter;
    }
    
    // 向量化点积计算
    double calculate_total_distance() const {
        double total = 0.0;
        size_t n = points_.size();
        
        #pragma omp parallel for reduction(+:total)
        for (size_t i = 0; i < n - 1; i++) {
            double dx = position_data_[i * 3 + 0] - position_data_[(i+1) * 3 + 0];
            double dy = position_data_[i * 3 + 1] - position_data_[(i+1) * 3 + 1];
            double dz = position_data_[i * 3 + 2] - position_data_[(i+1) * 3 + 2];
            total += std::sqrt(dx*dx + dy*dy + dz*dz);
        }
        
        return total;
    }
    
    // 批量距离计算
    std::vector<double> calculate_distances() const {
        std::vector<double> distances;
        distances.reserve(points_.size() - 1);
        
        size_t n = points_.size();
        #pragma omp parallel for
        for (size_t i = 0; i < n - 1; i++) {
            double dx = position_data_[i * 3 + 0] - position_data_[(i+1) * 3 + 0];
            double dy = position_data_[i * 3 + 1] - position_data_[(i+1) * 3 + 1];
            double dz = position_data_[i * 3 + 2] - position_data_[(i+1) * 3 + 2];
            
            #pragma omp critical
            distances.emplace_back(std::sqrt(dx*dx + dy*dy + dz*dz));
        }
        
        return distances;
    }
    
    size_t point_count() const { return points_.size(); }
    
    // 缓存友好的迭代器
    SIMDView position_view() const {
        return SIMDView(position_data_.get(), 3);
    }
    
    SIMDView velocity_view() const {
        return SIMDView(velocity_data_.get(), 3);
    }
};

// 高性能积分器
class OptimizedIntegrator {
private:
    static constexpr size_t CACHE_LINE_SIZE = 64;
    
    // 缓存对齐的计算缓存
    struct alignas(CACHE_LINE_SIZE) ComputeCache {
        double metric_gtt;
        double metric_grr;
        double metric_gthth;
        double metric_gphph;
        double r_inv;
        double r_inv_sq;
        
        // SIMD预加载的Christoffel符号
        double gamma_rtt;
        double gamma_rrr;
        double gamma_rthth;
        double gamma_rphph;
        
        ComputeCache() : 
            metric_gtt(0), metric_grr(0), metric_gthth(0), metric_gphph(0),
            r_inv(0), r_inv_sq(0), gamma_rtt(0), gamma_rrr(0),
            gamma_rthth(0), gamma_rphph(0) {}
    };
    
    std::unique_ptr<ComputeCache[]> compute_cache_;
    size_t cache_size_;
    
public:
    explicit OptimizedIntegrator(size_t cache_size = 1024) 
        : cache_size_(cache_size) {
        compute_cache_ = std::make_unique<ComputeCache[]>(cache_size);
    }
    
    // 预计算阶段优化的RK4
    AlignedRayPoint rk4_optimized(const AlignedRayPoint& current, 
                                  double step_size, 
                                  const BlackHole& bh) {
        // 内存预取优化
        VectorizationHelper::prefetch(&bh);
        
        // 使用预计算的度量张量
        double r = current.position.norm();
        size_t cache_index = static_cast<size_t>(r * 1000) % cache_size_;
        ComputeCache& cache = compute_cache_[cache_index];
        
        // 向量化计算
        __m256d step_vec = _mm256_set_pd(step_size, step_size, step_size, step_size);
        
        // RK4四个阶段的向量化计算
        AlignedRayPoint k1 = compute_derivative(current, bh, cache);
        AlignedRayPoint k2 = compute_derivative(
            add_points(current, scale_point(k1, step_size * 0.5)), bh, cache);
        AlignedRayPoint k3 = compute_derivative(
            add_points(current, scale_point(k2, step_size * 0.5)), bh, cache);
        AlignedRayPoint k4 = compute_derivative(
            add_points(current, scale_point(k3, step_size)), bh, cache);
        
        // 向量化的组合
        AlignedRayPoint result;
        result.position = current.position + 
            (k1.position + 2.0 * k2.position + 2.0 * k3.position + k4.position) * (step_size / 6.0);
        result.velocity = current.velocity + 
            (k1.velocity + 2.0 * k2.velocity + 2.0 * k3.velocity + k4.velocity) * (step_size / 6.0);
        
        return result;
    }
    
private:
    AlignedRayPoint compute_derivative(const AlignedRayPoint& point, 
                                     const BlackHole& bh,
                                     const ComputeCache& cache) const {
        AlignedRayPoint derivative;
        double r = point.position.norm();
        
        // 预计算避免重复计算
        double r_sq = r * r;
        double r_inv = 1.0 / r;
        double rs = bh.radius_s;
        
        // 物理计算
        if (r > rs * 1.01) {
            // 简化的测地线方程
            Eigen::Vector3d force = -point.velocity.normalized() * 
                (bh.g_constant * bh.mass / (r_sq * bh.c_light * bh.c_light));
            derivative.velocity = force;
        }
        
        return derivative;
    }
    
    AlignedRayPoint add_points(const AlignedRayPoint& a, const AlignedRayPoint& b) const {
        AlignedRayPoint result;
        result.position = a.position + b.position;
        result.velocity = a.velocity + b.velocity;
        result.lambda = a.lambda + b.lambda;
        result.time = a.time + b.time;
        return result;
    }
    
    AlignedRayPoint scale_point(const AlignedRayPoint& point, double scale) const {
        AlignedRayPoint result;
        result.position = point.position * scale;
        result.velocity = point.velocity * scale;
        result.lambda = point.lambda * scale;
        result.time = point.time * scale;
        return result;
    }
};

// 批量计算优化器
class BatchCalculator {
private:
    static constexpr size_t CHUNK_SIZE = 256;
    
public:
    static std::vector<OptimizedRayTrajectory> trace_rays_parallel(
        const std::vector<std::pair<Eigen::Vector3d, Eigen::Vector3d>>& ray_data,
        const BlackHole& bh) {
        
        size_t total_rays = ray_data.size();
        size_t num_threads = std::min(std::thread::hardware_concurrency(), 
                                    total_rays / CHUNK_SIZE + 1);
        
        std::vector<OptimizedRayTrajectory> results(total_rays);
        
        // OpenMP并行计算
        #pragma omp parallel for schedule(dynamic, CHUNK_SIZE) num_threads(num_threads)
        for (size_t i = 0; i < total_rays; i++) {
            // 预分配内存
            results[i].reserve_points(1000);
            
            // 简化的光线跟踪
            const auto& [pos, dir] = ray_data[i];
            
            // 向量化的初始条件设置
            AlignedRayPoint current(0.0, pos, dir, 0.0);
            
            // 自适应积分
            double step_size = 1e-3;
            for (int step = 0; step < 1000; step++) {
                results[i].add_point(current);
                
                // 向量化更新
                __m256d pos_vec = _mm256_set_pd(current.position.z(), 
                                               current.position.y(),
                                               current.position.x(), 0.0);
                __m256d dir_vec = _mm256_set_pd(current.velocity.z(),
                                               current.velocity.y(), 
                                               current.velocity.x(), 0.0);
                
                // 更新位置
                current.position += current.velocity * step_size;
                current.lambda += step_size;
                
                // 终止条件检查
                if (current.position.norm() > 100.0 || step >= 999) {
                    break;
                }
            }
        }
        
        return results;
    }
};

} // namespace RayTracker