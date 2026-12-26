@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PY=.venv\Scripts\python.exe"
where code || goto fail
if not exist requirements.txt goto fail
if not exist "%PY%" (
    py -3.11 -m venv .venv || goto fail
)
"%PY%" -c "import sys; assert sys.prefix != sys.base_prefix; print(sys.executable)" || goto fail
"%PY%" -m pip install -r requirements.txt || goto fail
"%PY%" -m pip check || goto fail
"%PY%" -c "import numpy, matplotlib, sklearn; print('NumPy',numpy.__version__,'Matplotlib',matplotlib.__version__,'scikit-learn',sklearn.__version__)" || goto fail
for %%E in (ms-python.python ms-python.vscode-pylance ms-python.debugpy) do (
    call code --install-extension %%E || goto fail
)
if not exist ".vscode" mkdir ".vscode"
if not exist ".vscode\settings.json" (
    >".vscode\settings.json" echo {"python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python.exe"}
)
call ".venv\Scripts\activate.bat" || goto fail
call code . || goto fail
echo Setup complete. In VS Code select the .venv interpreter.
exit /b 0
:fail
echo Setup stopped. Check the error above.
exit /b 1
