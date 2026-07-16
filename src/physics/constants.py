"""
Physical constants used throughout the Blackbody Spectrum Explorer.

All values are in SI units unless otherwise stated.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PhysicalConstants:
    """
    Collection of fundamental physical constants.
    """

    # Speed of light (m/s)
    c: float = 299_792_458.0

    # Planck constant (J·s)
    h: float = 6.626_070_15e-34

    # Boltzmann constant (J/K)
    k_B: float = 1.380_649e-23

    # Stefan–Boltzmann constant (W·m⁻²·K⁻⁴)
    sigma: float = 5.670_374_419e-8

    # Wien displacement constant (m·K)
    b: float = 2.897_771_955e-3


# Singleton instance
CONSTANTS = PhysicalConstants()