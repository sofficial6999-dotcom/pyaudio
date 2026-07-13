Traceback (most recent call last):
  File "C:\Users\Shreyas\AppData\Roaming\Python\Python314\site-packages\speech_recognition\__init__.py", line 105, in get_pyaudio
    import pyaudio
ModuleNotFoundError: No module named 'pyaudio'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "c:\Users\Shreyas\Documents\tts\a.py", line 177, in <module>
    main()
    ~~~~^^
    original_text = speech_to_text()
  File "c:\Users\Shreyas\Documents\tts\a.py", line 45, in speech_to_text
    with sr.Microphone() as source:
         ~~~~~~~~~~~~~^^
  File "C:\Users\Shreyas\AppData\Roaming\Python\Python314\site-packages\speech_recognition\__init__.py", line 77, in __init__
    self.pyaudio_module = self.get_pyaudio()
                          ~~~~~~~~~~~~~~~~^^
  File "C:\Users\Shreyas\AppData\Roaming\Python\Python314\site-packages\speech_recognition\__init__.py", line 107, in get_pyaudio
    raise AttributeError("Could not find PyAudio; check installation")
AttributeError: Could not find PyAudio; check installation
PS C:\Users\Shreyas\Documents\tts> pip install pyaudio
Collecting pyaudio
  Using cached PyAudio-0.2.14.tar.gz (47 kB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Building wheels for collected packages: pyaudio
  Building wheel for pyaudio (pyproject.toml) ... error
  error: subprocess-exited-with-error
  
  × Building wheel for pyaudio (pyproject.toml) did not run successfully.
  │ exit code: 1
  ╰─> [22 lines of output]
      WARNING:root:Warning: VCPKG_PATH envrionment variable not set.
      C:\Users\Shreyas\AppData\Local\Temp\pip-build-env-_v50xa1t\overlay\Lib\site-packages\setuptools\dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
      !!
      
              ********************************************************************************
              Please consider removing the following classifiers in favor of a SPDX license expression:
      
              License :: OSI Approved :: MIT License
      
              See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
              ********************************************************************************
      
      !!
        self._finalize_license_expression()
      INFO:root:running bdist_wheel
      INFO:root:running build
      INFO:root:running build_py
      INFO:root:creating build\lib.win-amd64-cpython-314\pyaudio
      INFO:root:copying src\pyaudio\__init__.py -> build\lib.win-amd64-cpython-314\pyaudio
      INFO:root:running build_ext
      INFO:root:building 'pyaudio._portaudio' extension
      error: Microsoft Visual C++ 14.0 or greater is required. Get it with "Microsoft C++ Build Tools": https://visualstudio.microsoft.com/visual-cpp-build-tools/
      [end of output]
  note: This error originates from a subprocess, and is likely not a problem with pip.
  ERROR: Failed building wheel for pyaudio
Failed to build pyaudio

[notice] A new release of pip is available: 26.1.1 -> 26.1.2
[notice] To update, run: python.exe -m pip install --upgrade pip
error: failed-wheel-build-for-install

× Failed to build installable wheels for some pyproject.toml based projects
╰─> pyaudio
PS C:\Users\Shreyas\Documents\tts> ^C
PS C:\Users\Shreyas\Documents\tts>  python.exe -m pip install --upgrade pi
Collecting pi
  Downloading pi-0.1.2.tar.gz (5.1 kB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Building wheels for collected packages: pi
  Building wheel for pi (pyproject.toml) ... done
  Created wheel for pi: filename=pi-0.1.2-py3-none-any.whl size=7137 sha256=9b8b95827629e94f96f1cae9da60eb0617bfcf0762f5429b7f7111d938e01ed1
  Stored in directory: c:\users\shreyas\appdata\local\pip\cache\wheels\a7\60\93\b17f55993112ebeaef9f049dab1278e0c5114cb0655c45a2f0
Successfully built pi
Installing collected packages: pi
Successfully installed pi-0.1.2

[notice] A new release of pip is available: 26.1.1 -> 26.1.2
[notice] To update, run: python.exe -m pip install --upgrade pip
PS C:\Users\Shreyas\Documents\tts> 
