// Finds the full state, and what is unknown about the chain, from noisy encoder readings.
//
// The C++ counterpart of state_estimator.py, which explains the method: an extended Kalman
// filter that processes all readings of one control interval together.  Unlike there, a
// reading that is not a number is skipped instead of refused, so the estimate follows the
// model while a sensor is out.
#pragma once

#include <memory>

#include "chain_solver.h"

namespace chain {

constexpr int kMaxUnknowns = 3 * 8 + 5;

// Must match _EstimatorSettings in native_controller.py, which fills it.
struct EstimatorSettings {
    double tick_s;       // time between readings
    double reading_std;  // noise of one joint reading, rad
    double cart_reading_std;  // noise of one reading of the cart position, m
    double offset_std;   // how far the zero of a joint encoder may be off, rad
    double initial_rate_std, cart_rate_drift, link_rate_drift;
    double surprise_limit, push_std, cart_friction_curve_error, relinearization_step;
    // A belt loop between the cart and a motor whose sensor reads the cart position; 0 stiffness: rigid.
    double belt_stiffness;   // N, force per relative stretch
    double belt_length;      // m, the whole loop
    double belt_to_motor;    // m, from the cart at position 0 to the motor, which sits on the positive side
    double rotor_mass;       // kg, the part of the cart's mass on the motor's side of the belt
    // Per link mass scales, cart damping scale, per link joint damping scales, cart dry friction,
    // per link joint dry friction, log of the two friction speeds, motor lag in ticks.
    double prior[kMaxUnknowns], prior_std[kMaxUnknowns], lower[kMaxUnknowns], upper[kMaxUnknowns];
    int ticks, linearization_ticks, relinearized_intervals, max_linearizations;
};

class StateEstimator {
  public:
    static std::unique_ptr<StateEstimator> create(int n_links, const ModelData& model, double force_limit,
                                                  const EstimatorSettings& settings);  // null: unsupported link count
    virtual ~StateEstimator() = default;

    // Start from one reading (cart position, joint angles) of a chain at rest.
    virtual void reset(const double* reading) = 0;
    // `readings` were taken after every tick of the last interval (ticks x (1 + links)), in which
    // `forces` were commanded.  Returns false when the estimate broke down; it then follows the model.
    virtual bool update(const double* readings, const double* forces) = 0;
    // Motion of one interval under the commanded forces.  `state` and `acting` are changed in place.
    virtual void predict(double* state, double& acting, const double* forces) = 0;
    // The same for forces that leave out the cart's friction.  Writes the forces to command.
    virtual void compensate(double* state, double& acting, const double* planned, double* forces) = 0;
    // Move a state to the moment when a command given then takes effect.
    virtual void lead(double* state, double acting) = 0;

    virtual const double* state() const = 0;
    virtual double acting_force() const = 0;  // what the motor delivers at the moment of state()
    virtual const double* unknowns() const = 0;
    virtual const double* offsets() const = 0;
    virtual bool pushed() const = 0;  // something outside pushed the chain in the last interval
};

}  // namespace chain
