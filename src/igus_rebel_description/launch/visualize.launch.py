from ament_index_python.packages import get_package_share_directory
import launch
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution, FindExecutable
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue
import os


def generate_launch_description():
    pkg_path = get_package_share_directory("igus_rebel_description")

    # URDF/XACRO path
    urdf_model_path = os.path.join(pkg_path, "urdf/igus_rebel/igus_rebel_merge.xacro")

    # Properly wrap robot_description for ROS 2 Humble+
    robot_description = ParameterValue(
        Command([
            PathJoinSubstitution([FindExecutable(name="xacro")]),
            " ",
            urdf_model_path
        ]),
        value_type=str
    )

    rviz_config_path = os.path.join(pkg_path, "rviz", "rviz.rviz")

    # Nodes
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[{"robot_description": robot_description}]
    )

    joint_state_publisher_gui_node = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        name="joint_state_publisher_gui",
        condition=launch.conditions.IfCondition(LaunchConfiguration('gui'))
    )

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output='screen',
        arguments=["-d", rviz_config_path]
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            name='gui',
            default_value='True',
            description="Flag to enable Joint State Publisher GUI"
        ),
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])

