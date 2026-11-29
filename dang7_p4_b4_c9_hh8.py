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

def bt_dang7_p4_b4_c9_hh8(self):
    # Dạng 7: Tứ giác có hai góc vuông đối diện và hai đường chéo cắt nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.choice([3, 6, 9])
        ad = ab * 4 // 3
        cd = random.choice([2, 4, 6])
        bc_sq = ab*ab + ad*ad - cd*cd

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,2.5);\n'
            '\\coordinate (A) at (2.8,3.6);\n'
            '\\coordinate (D) at (4.5,1.2);\n'
            '\\coordinate (C) at (1.5,0);\n'
            '\\coordinate (O) at (intersection of A--C and B--D);\n'
            '\\coordinate (H) at ($(B)!(A)!(D)$);\n'
            '\\coordinate (K) at ($(B)!(C)!(D)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
            '\\draw[line width=1pt, dashed] (A)--(H) (C)--(K);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\fill (O) circle (1pt) node[above right] {$O$};\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tứ giác $ABCD$ có $\\widehat{B} = \\widehat{D} = 90^\\circ$. Hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Kẻ $AH \\perp BD$ tại $H$ và $CK \\perp BD$ tại $K$.\\\\
a) Chứng minh $\\Delta AHO \\backsim \\Delta CKO$.\\\\
b) Biết $AB = %s\\text{ cm}$, $AD = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $BC = \\sqrt{%s}\\text{ cm}$. Tính tỉ số $\\dfrac{AH}{CK}$.'''
            % (ab, ad, cd, bc_sq)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta AHO$ (vuông tại $H$) và $\\Delta CKO$ (vuông tại $K$) có:\\\\
$\\widehat{AOH} = \\widehat{COK}$ (hai góc đối đỉnh).\\\\
Do đó $\\Delta AHO \\backsim \\Delta CKO$ (một cặp góc nhọn bằng nhau).
\\item Ta có hai tam giác $\\Delta OAB$ và $\\Delta OBC$ chung chiều cao hạ từ $B$ xuống $AC$ nên $\\dfrac{S_{\\Delta OAB}}{S_{\\Delta OBC}} = \\dfrac{OA}{OC}$.\\\\
Tương tự, $\\dfrac{S_{\\Delta OAD}}{S_{\\Delta OCD}} = \\dfrac{OA}{OC}$.\\\\
Suy ra $\\dfrac{S_{\\Delta ABD}}{S_{\\Delta CBD}} = \\dfrac{S_{\\Delta OAB} + S_{\\Delta OAD}}{S_{\\Delta OBC} + S_{\\Delta OCD}} = \\dfrac{OA}{OC}$.\\\\
Mặt khác, $\\Delta ABD$ vuông tại $B$ và $\\Delta CBD$ vuông tại $D$ nên:\\\\
$S_{\\Delta ABD} = \\dfrac{1}{2} AB \\cdot AD = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$;\\\\
$S_{\\Delta CBD} = \\dfrac{1}{2} CD \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot \\sqrt{%s}$.\\\\
Từ $\\Delta AHO \\backsim \\Delta CKO$ (chứng minh ở câu a) suy ra:\\\\
$\\dfrac{AH}{CK} = \\dfrac{OA}{OC} = \\dfrac{S_{\\Delta ABD}}{S_{\\Delta CBD}} = \\dfrac{%s}{%s\\sqrt{%s}}$.
\\end{enumEX}'''
            % (hinh_ve, ab, ad, fmt_vn(Fraction(ab*ad, 2)), cd, bc_sq, ab*ad, cd, bc_sq)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
