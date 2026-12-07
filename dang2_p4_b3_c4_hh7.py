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

def bt_dang2_p4_b3_c4_hh7(self):
    # Dạng 2: Chứng minh bắc cầu qua tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_xOy = random.choice([40, 50, 60, 70, 80])
        half_ang = ang_xOy // 2
        len_OA = random.randint(3, 7)
        len_AC = random.randint(2, 6)
        len_OC = len_OA + len_AC
        ang_AMC = random.choice([105, 110, 115, 120, 125])

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (x) at (4.5,1.8);\n"
            "\\coordinate (y) at (4.5,-1.8);\n"
            "\\coordinate (z) at (4.8,0);\n"
            "\\coordinate (A) at ($(O)!0.45!(x)$);\n"
            "\\coordinate (C) at ($(O)!0.85!(x)$);\n"
            "\\coordinate (B) at ($(O)!0.45!(y)$);\n"
            "\\coordinate (D) at ($(O)!0.85!(y)$);\n"
            "\\coordinate (M) at (2.8,0);\n"
            "\\draw[line width=1pt] (O)--(x) (O)--(y) (O)--(z) (A)--(M)--(B) (C)--(M)--(D);\n"
            "\\fill (O) circle (1pt) node[left] {$O$};\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (C) circle (1pt) node[above] {$C$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (M) circle (1pt) node[above right] {$M$};\n"
            "\\node[above] at (x) {$x$};\n"
            "\\node[below] at (y) {$y$};\n"
            "\\node[right] at (z) {$z$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho góc nhọn $\\widehat{xOy} = %s^\\circ$ có tia phân giác $Oz$. Trên tia $Ox$ lấy hai điểm $A, C$ sao cho $OA = %s\\text{ cm}$, $OC = %s\\text{ cm}$; trên tia $Oy$ lấy hai điểm $B, D$ sao cho $OB = %s\\text{ cm}$, $OD = %s\\text{ cm}$. Lấy điểm $M$ bất kì trên tia $Oz$ ($M \\neq O$). \\\\*
            a) Chứng minh rằng $\\Delta OAM = \\Delta OBM$ và $\\Delta OCM = \\Delta ODM$. \\\\*
            b) Chứng minh rằng $\\Delta ACM = \\Delta BDM$, từ đó tính số đo $\\widehat{BMD}$ biết $\\widehat{AMC} = %s^\\circ$.
            %s'''
            % (ang_xOy, len_OA, len_OC, len_OA, len_OC, ang_AMC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $Oz$ là tia phân giác của $\\widehat{xOy} = %s^\\circ$ nên $\\widehat{xOz} = \\widehat{yOz} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\*
            Xét $\\Delta OAM$ và $\\Delta OBM$ có:\\\\*
            $OA = OB = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{AOM} = \\widehat{BOM} = %s^\\circ$ (chứng minh trên);\\\\*
            $OM$ là cạnh chung.\\\\*
            Vậy $\\Delta OAM = \\Delta OBM$ (c.g.c).\\\\*
            Tương tự, xét $\\Delta OCM$ và $\\Delta ODM$ có:\\\\*
            $OC = OD = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{COM} = \\widehat{DOM} = %s^\\circ$ (chứng minh trên);\\\\*
            $OM$ là cạnh chung.\\\\*
            Vậy $\\Delta OCM = \\Delta ODM$ (c.g.c).
            \\item Trên tia $Ox$, vì $OA < OC$ ($%s\\text{ cm} < %s\\text{ cm}$) nên điểm $A$ nằm giữa hai điểm $O$ và $C$, suy ra $AC = OC - OA = %s - %s = %s\\text{ cm}$.\\\\*
            Tương tự trên tia $Oy$, $BD = OD - OB = %s - %s = %s\\text{ cm}$, do đó $AC = BD$.\\\\*
            Từ $\\Delta OAM = \\Delta OBM$ suy ra $AM = BM$ và $\\widehat{OAM} = \\widehat{OBM}$ (các cạnh và góc tương ứng).\\\\*
            Từ $\\widehat{OAM} = \\widehat{OBM}$ suy ra $\\widehat{CAM} = \\widehat{DBM}$ (vì lần lượt kề bù với hai góc bằng nhau).\\\\*
            Xét $\\Delta ACM$ và $\\Delta BDM$ có:\\\\*
            $AC = BD = %s\\text{ cm}$ (chứng minh trên);\\\\*
            $\\widehat{CAM} = \\widehat{DBM}$ (chứng minh trên);\\\\*
            $AM = BM$ (chứng minh trên).\\\\*
            Vậy $\\Delta ACM = \\Delta BDM$ (c.g.c). Suy ra $\\widehat{BMD} = \\widehat{AMC} = %s^\\circ$ (hai góc tương ứng).
            \\end{enumEX}'''
            % (ang_xOy, ang_xOy, half_ang, len_OA, half_ang, len_OC, half_ang, len_OA, len_OC, len_OC, len_OA, len_AC, len_OC, len_OA, len_AC, len_AC, ang_AMC)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
