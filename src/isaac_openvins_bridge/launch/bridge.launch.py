from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    default_config_path = os.path.join(
        get_package_share_directory('isaac_openvins_bridge'),
        'config',
        'isaac_sensor.yaml'
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'config_path',
            default_value=default_config_path,
            description='Path to the calibrated OpenVINS YAML configuration file.'
        ),
        DeclareLaunchArgument(
            'use_stereo',
            default_value='true',
            description='Run OpenVINS with stereo camera input.'
        ),
        Node(
            package='ov_msckf',
            executable='ov_msckf_node',
            name='vio_estimator',
            output='screen',
            parameters=[{
                "config_path": LaunchConfiguration('config_path'),
                "verbosity": "INFO",
                "use_stereo": LaunchConfiguration('use_stereo')
            }],
            remappings=[
                ('/ov_msckf/imu0', '/sim/imu'),
                ('/ov_msckf/cam0/image_raw', '/sim/left/image'),
                ('/ov_msckf/cam1/image_raw', '/sim/right/image')
            ]
        )
    ])
