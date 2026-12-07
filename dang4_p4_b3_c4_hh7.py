import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang4_p4_b3_c4_hh7(self):
    # Dạng 4: Kĩ thuật trừ góc tạo góc xen giữa
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_OA = random.randint(5, 10)
        len_OC = random.randint(3, 8)
        len_AC = random.randint(4, 9)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,2.5);\n"
            "\\coordinate (A) at (-2.2,0);\n"
            "\\coordinate (B) at (1.5,-0.5);\n"
            "\\coordinate (C) at (-0.4,0.2);\n"
            "\\coordinate (D) at (2.4,1.2);\n"
            "\\draw[line width=1pt] (O)--(A)--(B)--cycle (O)--(C)--(D)--cycle (A)--(C) (B)--(D);\n"
            "\\fill (O) circle (1pt) node[above] {$O$};\n"
            "\\fill (A) circle (1pt) node[left] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (C) circle (1pt) node[below left] {$C$};\n"
            "\\fill (D) circle (1pt) node[right] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho hai tam giác đều $\\Delta OAB$ và $\\Delta OCD$ có chung đỉnh $O$ với $OA = %s\\text{ cm}$, $OC = %s\\text{ cm}$, sao cho tia $OC$ nằm giữa hai tia $OA, OB$ và tia $OB$ nằm giữa hai tia $OC, OD$ (biết trong tam giác đều ba cạnh bằng nhau và ba góc đều bằng $60^\\circ$). \\\\*
            a) Chứng minh rằng $\\Delta OAC = \\Delta OBD$. \\\\*
            b) Tính độ dài đoạn thẳng $BD$ biết $AC = %s\\text{ cm}$, và chứng minh $\\widehat{OAC} = \\widehat{OBD}$.
            %s'''
            % (len_OA, len_OC, len_AC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $\\Delta OAB$ và $\\Delta OCD$ là các tam giác đều nên:\\\\*
            $OA = OB = %s\\text{ cm}$, $OC = OD = %s\\text{ cm}$ và $\\widehat{AOB} = \\widehat{COD} = 60^\\circ$.\\\\*
            Vì tia $OC$ nằm giữa hai tia $OA$ và $OB$ nên $\\widehat{AOC} + \\widehat{COB} = \\widehat{AOB} = 60^\\circ \\Rightarrow \\widehat{AOC} = 60^\\circ - \\widehat{COB}$.\\\\*
            Vì tia $OB$ nằm giữa hai tia $OC$ và $OD$ nên $\\widehat{COB} + \\widehat{BOD} = \\widehat{COD} = 60^\\circ \\Rightarrow \\widehat{BOD} = 60^\\circ - \\widehat{COB}$.\\\\*
            Do đó $\\widehat{AOC} = \\widehat{BOD}$.\\\\*
            Xét $\\Delta OAC$ và $\\Delta OBD$ có:\\\\*
            $OA = OB$ (chứng minh trên);\\\\*
            $\\widehat{AOC} = \\widehat{BOD}$ (chứng minh trên);\\\\*
            $OC = OD$ (chứng minh trên).\\\\*
            Vậy $\\Delta OAC = \\Delta OBD$ (c.g.c).
            \\item Từ $\\Delta OAC = \\Delta OBD$ (chứng minh ở câu a), suy ra:\\\\*
            - $BD = AC = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*
            - $\\widehat{OAC} = \\widehat{OBD}$ (hai góc tương ứng).
            \\end{enumEX}'''
            % (len_OA, len_OC, len_AC)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
