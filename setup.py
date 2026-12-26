from pathlib import Path
import shutil
from setuptools import setup
from setuptools.command.build_py import build_py


class _BuildPyWithPth(build_py):
    def run(self):
        super().run()
        pth = Path(__file__).parent / "trpy_cevirici.pth"
        if pth.exists():
            shutil.copy2(pth, Path(self.build_lib) / pth.name)


setup(cmdclass={"build_py": _BuildPyWithPth})
