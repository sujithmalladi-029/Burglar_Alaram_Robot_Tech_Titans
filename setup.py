from setuptools import find_packages, setup

package_name = 'burglar_alarm_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='malladi-sujith-babu',
    maintainer_email='sujithmalladi@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'camera_publisher = burglar_alarm_robot.camera_publisher:main',
        'motion_detector = burglar_alarm_robot.motion_detector:main',
        'siren_server = burglar_alarm_robot.siren_server:main',
        'siren_client = burglar_alarm_robot.siren_client:main',
    ],
},

)
