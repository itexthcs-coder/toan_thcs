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


def bt_dang12_p2_b3_c6_ds6(self):
    # Dạng 12: Hoàn thiện sơ đồ tháp cộng 3 tầng (ô trên bằng tổng hai ô kề hàng dưới, TikZ)
    while True:
        b = random.choice([12, 15, 18, 20, 25])
        x1 = random.choice([i for i in range(-5, 6) if i != 0])
        x2 = random.choice([i for i in range(-8, 8) if i != 0 and i != -x1])
        x3 = random.choice([i for i in range(-6, 9) if i != 0 and i != -x2])
        y1 = x1 + x2
        y2 = x2 + x3
        z1 = y1 + y2
        if y1 != 0 and y2 != 0 and z1 != 0 and abs(z1) < 25 and math.gcd(abs(x1), b) == 1 and math.gcd(abs(x2), b) == 1 and math.gcd(abs(y2), b) == 1:
            break

    # Cho biet (1) x1/b, (2) x2/b, va (3) o giua phai y2/b -> tim x3/b (A), y1/b (B), z1/b (C)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.88, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0)--(2.4,3.4)--(4.8,0);\n'
        '\\draw[line width=1pt] (1.2,1.7)--(2.4,0)--(3.6,1.7);\n'
        '\\foreach \\px/\\py in {2.4/3.4, 1.2/1.7, 3.6/1.7, 0/0, 2.4/0, 4.8/0}{\n'
        '  \\fill[white] (\\px,\\py) circle (0.58cm);\n'
        '  \\draw[line width=1pt] (\\px,\\py) circle (0.58cm);\n'
        '}\n'
        '\\node at (2.4,3.4) {$C$};\n'
        '\\node at (1.2,1.7) {$B$};\n'
        '\\node at (3.6,1.7) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (0,0) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (2.4,0) {$\\dfrac{%s}{%s}$};\n'
        '\\node at (4.8,0) {$A$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (y2, b, x1, b, x2, b)
    )

    fA = Fraction(x3, b)
    fB = Fraction(y1, b)
    fC = Fraction(z1, b)
    fSumAll = fA + fB + fC

    noidungcauhoi = ('Trong sơ đồ ba tầng sau, số trong mỗi ô ở hàng trên bằng tổng của hai số trong hai ô kề nó ở hàng dưới:\n%s\nXét tính đúng, sai của các khẳng định về các phân số cần điền vào các vị trí $A, B, C$:' % (tikz))

    l1 = [
        ('\\True Phân số điền vào ô $B$ là $\\dfrac{%s}{%s}$' % (y1, b),
         'Đúng. $B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (x1, b, x2, b, y1, b)),
        ('Phân số điền vào ô $B$ là $\\dfrac{%s}{%s}$' % (-y1, b),
         'Sai. Tính tổng đúng: $B = \\dfrac{%s + (%s)}{%s} = \\dfrac{%s}{%s}$.' % (x1, x2, b, y1, b))
    ]
    l2 = [
        ('\\True Phân số điền vào ô $A$ là $\\dfrac{%s}{%s}$' % (x3, b),
         'Đúng. $A = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (y2, b, x2, b, x3, b)),
        ('Phân số điền vào ô $A$ là $\\dfrac{%s}{%s}$' % (y2 + x2, b),
         'Sai. Muốn tìm $A$ phải lấy ô trên $\\dfrac{%s}{%s}$ trừ đi ô $\\dfrac{%s}{%s}$, được $\\dfrac{%s}{%s}$.' % (y2, b, x2, b, x3, b))
    ]
    l3 = [
        ('\\True Phân số điền vào ô đỉnh $C$ (dạng rút gọn nếu có) bằng $\\dfrac{%s}{%s}$' % (fC.numerator, fC.denominator) if fC.denominator > 1 else '\\True Số điền vào ô đỉnh $C$ bằng $%s$' % fC.numerator,
         'Đúng. $C = B + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (y2, b, y1, b, y2, b, z1, b)),
        ('Phân số điền vào ô đỉnh $C$ là $\\dfrac{%s}{%s}$' % (z1 + 2, b),
         'Sai. $C = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (y1, b, y2, b, z1, b))
    ]
    l4 = [
        ('\\True Tổng ba số ở ba vị trí $A + B + C$ bằng $\\dfrac{%s}{%s}$' % (fSumAll.numerator, fSumAll.denominator) if fSumAll.denominator > 1 else '\\True Tổng $A + B + C$ bằng $%s$' % fSumAll.numerator,
         'Đúng. $A + B + C = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (x3, b, y1, b, z1, b, x3 + y1 + z1, b)),
        ('Ô $C$ luôn bằng tổng của ba ô ở hàng dưới cùng $x_1 + x_2 + A$',
         'Sai. Vì ô giữa hàng dưới ($\\dfrac{%s}{%s}$) được cộng hai lần nên $C = \\dfrac{%s}{%s} + 2 \\cdot \\dfrac{%s}{%s} + A \\neq$ tổng ba ô đáy.' % (x2, b, x1, b, x2, b))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
