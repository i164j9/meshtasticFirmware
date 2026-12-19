#!/usr/bin/env python3
# trunk-ignore-all(ruff/F821)
# trunk-ignore-all(flake8/F821)

import os

Import("env")

WARNING_SOURCES = (
    "/Adafruit INA219/Adafruit_INA219.cpp",
    "/Adafruit TSL2591 Library/Adafruit_TSL2591.cpp",
    "/EmotiBit MLX90632/SparkFun_MLX90632_Arduino_Library.cpp",
    "/SparkFun MAX3010x Pulse and Proximity Sensor Library/MAX30105.cpp",
    "/SparkFun MAX3010x Pulse and Proximity Sensor Library/heartRate.cpp",
    "/ICM42670P/ICM42670P.cpp",
    "/DFRobot_BMM150/DFRobot_BMM150.cpp",
    "/Adafruit TSL2561/Adafruit_TSL2561_U.cpp",
    "/ClosedCube OPT3001/ClosedCube_OPT3001.cpp",
)

libdeps_root = f"{env.subst('$PROJECT_LIBDEPS_DIR')}/{env['PIOENV']}"
dependency_includes = []
if os.path.isdir(libdeps_root):
    for entry in os.scandir(libdeps_root):
        if entry.is_dir():
            dependency_includes.extend([entry.path, f"{entry.path}/src"])

framework_root = env.PioPlatform().get_package_dir("framework-arduinoespressif32")
framework_includes = [
    f"{framework_root}/libraries/SPI/src",
    f"{framework_root}/libraries/Wire/src",
]


def configure_dependency_diagnostics(node):
    try:
        path = node.get_abspath()
    except Exception:
        path = str(node)
    path = path.replace("\\", "/")
    flags = []
    if path.endswith(WARNING_SOURCES):
        flags.append("-w")
    if path.endswith(("/Crypto/AESEsp32.cpp", "/Adafruit NeoPixel/esp.c")):
        flags.append("-fno-lto")
    if flags:
        return env.Object(
            node,
            CCFLAGS=env["CCFLAGS"] + flags,
            CPPPATH=env["CPPPATH"] + dependency_includes + framework_includes,
        )
    return node


env.AddBuildMiddleware(configure_dependency_diagnostics)
