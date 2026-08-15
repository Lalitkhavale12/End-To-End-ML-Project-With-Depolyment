from setuptools import find_packages, setup  # noqa: I001
from typing import List  # noqa: UP035

HYPEN_E_DOT = "-e ."


def get_requirements(file_path: str) -> List[str]:  # noqa: UP006
    """
    this function will return the list of the requirements
    """
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()  ## the problem is '\n'
        requirements = [x.replace("\n", "") for x in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

    return requirements


setup(
    name="ML Porject",
    version="0.0.1",
    author="Lalit Khavale",
    author_email="lalit.khavale24@vit.edu",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)
