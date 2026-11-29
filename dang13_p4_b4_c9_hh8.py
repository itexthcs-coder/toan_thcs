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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang13_p4_b4_c9_hh8(self):
    # Dạng 13: Tam giác vuông đồng dạng trên hệ trục tọa độ Oxy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
        oa, ob, ab = random.choice(bo_so)
        oc = random.choice([2, 3, 4])
        ac = oa + oc
        ch = Fraction(ac * ob, ab)
        s_abc = Fraction(ac * ob, 2)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[->, line width=1pt] (-1,0)--(5,0) node[below] {$x$};\n'
            '\\draw[->, line width=1pt] (0,-2.8)--(0,4) node[left] {$y$};\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (4,0);\n'
            '\\coordinate (C) at (0,-2);\n'
            '\\coordinate (H) at ($(A)!(C)!(B)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (C)--(H);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\fill (H) circle (1pt) node[above right] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Trên mặt phẳng tọa độ $Oxy$ (đơn vị trên các trục là $\\text{cm}$), cho các điểm $A(0; %s)$, $B(%s; 0)$ và $C(0; -%s)$. Gọi $H$ là chân đường vuông góc hạ từ $C$ xuống đường thẳng $AB$.\\\\
a) Chứng minh $\\Delta AHC \\backsim \\Delta AOB$.\\\\
b) Tính độ dài đoạn thẳng $CH$ và diện tích $\\Delta ABC$.'''
            % (oa, ob, oc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta AHC$ (vuông tại $H$) và $\\Delta AOB$ (vuông tại $O$) có góc nhọn $\\widehat{OAB}$ chung.\\\\
Vậy $\\Delta AHC \\backsim \\Delta AOB$ (một cặp góc nhọn bằng nhau).
\\item Trên trục $Oy$, hai điểm $A(0; %s)$ và $C(0; -%s)$ nằm về hai phía của gốc tọa độ $O$ nên:\\\\
$OA = %s\\text{ cm}$, $OC = %s\\text{ cm} \\Rightarrow AC = OA + OC = %s + %s = %s\\text{ (cm)}$.\\\\
Trên trục $Ox$, điểm $B(%s; 0)$ cho ta $OB = %s\\text{ cm}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta AOB$ vuông tại $O$, ta có:\\\\
$AB = \\sqrt{OA^2 + OB^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ (cm)}$.\\\\
Từ $\\Delta AHC \\backsim \\Delta AOB$ suy ra $\\dfrac{CH}{OB} = \\dfrac{AC}{AB} \\Rightarrow CH = \\dfrac{AC \\cdot OB}{AB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\
Diện tích $\\Delta ABC$ là:\\\\
$S_{\\Delta ABC} = \\dfrac{1}{2} CH \\cdot AB = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (hinh_ve, oa, oc, oa, oc, oa, oc, ac, ob, ob, oa, ob, ab, ac, ob, ab, fmt_vn(ch), fmt_vn(ch), ab, fmt_vn(s_abc))
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
