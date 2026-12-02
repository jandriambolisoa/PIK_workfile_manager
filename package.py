name = "PIK_workfile_manager"

version = "0.1.2"

authors = [
    "Jeremy Andriambolisoa",
    "Léo Depoix",
]

description = \
    """
    A cross-DCC workfile manager for Piktura's pipeline.
    """

variants = [["maya-2027", "python-3.13"], ["houdini-21", "python-3.11"]]

requires = [
    "rez_production_context",
    "PIK_path_manager-0.1.4+"
]

uuid = "piktura.workfile_manager"

build_command = 'python {root}/build.py {install}'

def commands():
    from pathlib import Path

    env.PYTHONPATH.append("{root}/python")

    if "maya" in resolve:
        env.PYTHONPATH.append("{root}/maya/python")
        env.PYTHONPATH.append("{root}/maya/python/PIK_workfile_manager_maya")

    if "houdini" in resolve:
        env.PYTHONPATH.append(Path(f"{root}/houdini/python").resolve().as_posix())
        env.HOUDINI_PACKAGE_DIR.append(Path(f"{root}/houdini/packages").resolve().as_posix())
