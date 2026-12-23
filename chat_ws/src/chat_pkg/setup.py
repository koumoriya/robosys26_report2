# Copyright (c) 2026 Kou Moriyama
# SPDX-License-Identifier: Apache-2.0

from setuptools import find_packages, setup

package_name = 'chat_pkg'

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
    maintainer='Kou Moriyama',
    maintainer_email='s25c1112ud@chibatech.ac.jp',
    author='Kou Moriyama',
    author_email='s25c1112ud@chibatech.ac.jp',
    description='ROS 2 topic-based chat application.',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'chat_client = chat_pkg.chat_client:main',
        ],
    },
)
