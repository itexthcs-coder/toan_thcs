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

def bt_dang2_p4_b4_c9_hh8(self):
    # Dạng 2: Khai thác tính chất đường phân giác và tam giác vuông đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(6, 8, 10), (9, 12, 15), (12, 16, 20), (5, 12, 13)]
        ab, ac, bc = random.choice(bo_so)
        ad = Fraction(ac * ab, ab + bc)
        dc = ac - ad

        s_ab = fmt_vn(ab)
        s_ac = fmt_vn(ac)
        s_bc = fmt_vn(bc)
        s_ad = fmt_vn(ad)
        s_dc = fmt_vn(dc)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3.2);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (D) at (1.8,0);\n'
            '\\coordinate (E) at ($(B)!(C)!(D)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(E) (C)--(E);\n'
            '\\draw (A) rectangle ($(A)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và đường phân giác trong $BD$ ($D \\in AC$). Từ $C$ kẻ đường thẳng vuông góc với đường thẳng $BD$ tại $E$.\\\\
a) Chứng minh rằng $\\Delta ABD \\backsim \\Delta ECD$.\\\\
b) Chứng minh đẳng thức $AB \\cdot EC = AD \\cdot ED$ và tính độ dài các đoạn thẳng $AD, DC$.'''
            % (s_ab, s_ac)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta ABD$ (vuông tại $A$) và $\\Delta ECD$ (vuông tại $E$) có:\\\\
$\\widehat{ADB} = \\widehat{EDC}$ (hai góc đối đỉnh).\\\\
Do đó $\\Delta ABD \\backsim \\Delta ECD$ (một cặp góc nhọn bằng nhau).
\\item Vì $\\Delta ABD \\backsim \\Delta ECD$ (chứng minh ở câu a) nên ta có tỉ số các cạnh tương ứng:\\\\
$\\dfrac{AB}{EC} = \\dfrac{AD}{ED} \\Rightarrow AB \\cdot ED = AD \\cdot EC$ (và $\\dfrac{AB}{EC} = \\dfrac{BD}{CD}$).\\\\
Xét $\\Delta ABC$ có $BD$ là đường phân giác trong của góc $B$, theo tính chất đường phân giác ta có:\\\\
$\\dfrac{AD}{DC} = \\dfrac{AB}{BC}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta ABC$ vuông tại $A$, ta tính được:\\\\
$BC = \\sqrt{AB^2 + AC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ (cm)}$.\\\\
Suy ra $\\dfrac{AD}{DC} = \\dfrac{%s}{%s} \\Rightarrow \\dfrac{AD}{%s} = \\dfrac{DC}{%s} = \\dfrac{AD + DC}{%s + %s} = \\dfrac{%s}{%s}$.\\\\
Từ đó tính được $AD = %s\\text{ cm}$ và $DC = %s\\text{ cm}$.
\\end{enumEX}'''
            % (hinh_ve, s_ab, s_ac, s_bc, s_ab, s_bc, s_ab, s_bc, s_ab, s_bc, s_ac, ab + bc, s_ad, s_dc)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
