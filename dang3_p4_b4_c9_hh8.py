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

def bt_dang3_p4_b4_c9_hh8(self):
    # Dạng 3: Ứng dụng trường hợp đặc biệt trong hình thang vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 3)
        ab = 4 * k
        cd = 9 * k
        ad = 6 * k
        hieu = cd - ab
        bc_sq = ad * ad + hieu * hieu
        s_bc = "\\sqrt{%s}" % bc_sq if int(math.isqrt(bc_sq))**2 != bc_sq else str(int(math.isqrt(bc_sq)))

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (2,3);\n'
            '\\coordinate (H) at (2,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
            '\\draw[line width=1pt, dashed] (B)--(H);\n'
            '\\draw (A) rectangle ($(A)+(0.22,-0.22)$);\n'
            '\\draw (D) rectangle ($(D)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^\\circ$) có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $CD = %s\\text{ cm}$ và cạnh bên $BC = %s\\text{ cm}$.\\\\
a) Tính độ dài cạnh bên $AD$.\\\\
b) Chứng minh rằng $\\Delta ABD \\backsim \\Delta DAC$, từ đó suy ra hai đường chéo $AC$ và $BD$ vuông góc với nhau.'''
            % (ab, cd, s_bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Kẻ $BH \\perp CD$ tại $H$ ($H \\in CD$).\\\\
Tứ giác $ABHD$ có $\\widehat{A} = \\widehat{D} = \\widehat{BHD} = 90^\\circ$ nên $ABHD$ là hình chữ nhật.\\\\
Suy ra $DH = AB = %s\\text{ cm}$ và $BH = AD$.\\\\
Độ dài đoạn thẳng $HC$ là: $HC = CD - DH = %s - %s = %s\\text{ (cm)}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta BHC$ vuông tại $H$, ta có:\\\\
$BH^2 = BC^2 - HC^2 = %s - %s^2 = %s \\Rightarrow BH = %s\\text{ (cm)}$.\\\\
Vậy $AD = BH = %s\\text{ cm}$.
\\item Xét hai tam giác vuông $\\Delta ABD$ (vuông tại $A$) và $\\Delta DAC$ (vuông tại $D$) có:\\\\
$\\dfrac{AB}{DA} = \\dfrac{%s}{%s} = \\dfrac{2}{3}$ và $\\dfrac{AD}{DC} = \\dfrac{%s}{%s} = \\dfrac{2}{3}$.\\\\
Suy ra $\\dfrac{AB}{DA} = \\dfrac{AD}{DC}$, do đó $\\Delta ABD \\backsim \\Delta DAC$ (hai cạnh góc vuông tỉ lệ).\\\\
Gọi $O$ là giao điểm của $AC$ và $BD$. Từ $\\Delta ABD \\backsim \\Delta DAC$ suy ra $\\widehat{ABD} = \\widehat{DAC}$.\\\\
Trong $\\Delta ABD$ vuông tại $A$ có $\\widehat{ABD} + \\widehat{ADB} = 90^\\circ$, suy ra $\\widehat{DAC} + \\widehat{ADB} = 90^\\circ$.\\\\
Xét $\\Delta OAD$ có $\\widehat{AOD} = 180^\\circ - (\\widehat{OAD} + \\widehat{ODA}) = 180^\\circ - 90^\\circ = 90^\\circ$.\\\\
Vậy $AC \\perp BD$ tại $O$.
\\end{enumEX}'''
            % (hinh_ve, ab, cd, ab, hieu, bc_sq, hieu, ad*ad, ad, ad, ab, ad, ad, cd)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
