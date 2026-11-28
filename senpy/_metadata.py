#
#    Copyright 2026 Grupo de Sistemas Inteligentes (GSI) DIT, UPM
#
#    Licensed under the Apache License, Version 2.0 (the "License");
#    you may not use this file except in compliance with the License.
#    You may obtain a copy of the License at
#
#        http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS,
#    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#    See the License for the specific language governing permissions and
#    limitations under the License.
#

"""Small compatibility wrapper for installed distribution metadata."""

try:
    from importlib.metadata import PackageNotFoundError, distribution
except ImportError:  # Python < 3.8
    from importlib_metadata import PackageNotFoundError, distribution

from packaging.requirements import Requirement
from packaging.version import Version


def get_distribution(requirement):
    """Return a distribution when it satisfies a PEP 508 requirement.

    This replaces ``pkg_resources.get_distribution`` for Senpy's plugin
    dependency checks, including version constraints such as ``foo>=1.2``.
    """
    requirement = Requirement(requirement)
    dist = distribution(requirement.name)
    if requirement.specifier and not requirement.specifier.contains(
            Version(dist.version), prereleases=True):
        raise PackageNotFoundError(
            "{} does not satisfy {}".format(dist.metadata['Name'], requirement))
    return dist


__all__ = ['get_distribution', 'PackageNotFoundError']
