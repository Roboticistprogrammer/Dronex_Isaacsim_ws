# DroneX Isaac Sim: Visual Inertial Odometry Testing Platform

A comprehensive ROS 2 simulation framework for testing and validating the OpenVINS visual-inertial odometry (VIO) algorithm using NVIDIA Isaac Sim with autonomous drone simulation in realistic warehouse environments.

## Overview

DroneX Isaac Sim integrates cutting-edge simulation technology with robust VIO algorithms to provide researchers and developers with a powerful platform for autonomous aerial robotics development. This workspace enables:

- **Realistic Simulation**: NVIDIA Isaac Sim provides photorealistic rendering and accurate physics for drone flight simulation
- **Visual Inertial Odometry**: Integration of the OpenVINS algorithm for real-time pose estimation from camera and IMU data
- **Drone Autonomy**: Pegasus middleware for autonomous drone control and navigation
- **Warehouse Scenarios**: Pre-built warehouse environments for testing and validation
- **Multi-ROS Distribution Support**: Compatible with ROS 2 Humble and Jazzy on Ubuntu 22.04 and Ubuntu 24.04

## Repository Structure

- **`humble_ws/`** - ROS 2 Humble workspace with simulation and drone control packages
  - `src/` - Source code for all ROS 2 packages
    - `isaac_compressed_image_decoder/` - Image decompression from Isaac Sim
    - `isaac_openvins_bridge/` - OpenVINS integration bridge
    - `isaac_ros2_messages/` - Custom ROS 2 message definitions
    - `isaac_tutorials/` - Example scripts and configurations
    - `isaacsim/` - Isaac Sim launcher and control scripts
    - `dronex_bringup/` - Simulation startup and orchestration
    - `ackermann_control/` - Vehicle control implementation

- **`dockerfiles/`** - Docker containers for reproducible environments
  - Ubuntu 22.04 with Humble 
  - Python 3.12 pre-configured

- **`Docs/`** - Documentation and known issues

## Quick Start

### Prerequisites
- ROS 2 (Humble or Jazzy)
- NVIDIA Isaac Sim
- Python 3.10+

### Installation

```bash
cd humble_ws
colcon build
source install/setup.bash
```

### Running Simulations

```bash
ros2 launch dronex_bringup warehouse_simulation.py
```

## Features

- Real-time visual-inertial odometry testing
- Drone flight dynamics simulation
- Multi-sensor data fusion (camera, IMU, LiDAR)
- Custom message types for drone control
- RViz visualization configurations for multiple scenarios

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines, or check the [Issues](https://github.com/Roboticistprogrammer/Dronex_Isaacsim_ws/issues) tab for good first issues to get started.