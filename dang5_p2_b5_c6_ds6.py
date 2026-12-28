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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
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

def bt_dang5_p2_b5_c6_ds6(self):
    # Dạng 5: Đổi các đại lượng có giá trị phân số (giờ -> phút, ha -> m^2, tấn -> kg) (6.35 & LT1b)
    n1 = random.choice([3, 4, 5, 6, 10, 12])
    m1 = random.choice([i for i in range(1, n1) if math.gcd(i, n1) == 1])
    mins = (60 // n1) * m1

    n2 = random.choice([4, 5, 8, 10])
    m2 = random.choice([i for i in range(1, n2) if math.gcd(i, n2) == 1])
    sqm = (10000 // n2) * m2

    n3 = random.choice([4, 5, 8, 10])
    m3 = random.choice([i for i in range(1, n3) if math.gcd(i, n3) == 1])
    kgs = (1000 // n3) * m3

    noidungcauhoi = ('Xét tính đúng, sai của các phép đổi đơn vị sau đây:')

    l1 = [
        ('\\True $\\dfrac{%s}{%s}$ giờ bằng $%s$ phút' % (m1, n1, mins),
         'Đúng. $1$ giờ $= 60$ phút nên $\\dfrac{%s}{%s}$ giờ $= 60 \\cdot \\dfrac{%s}{%s} = %s$ phút.' % (m1, n1, m1, n1, mins)),
        ('$\\dfrac{%s}{%s}$ giờ bằng $%s$ phút' % (m1, n1, (100 // n1) * m1 if 100 % n1 == 0 else mins + 10),
         'Sai. $1$ giờ $= 60$ phút chứ không phải $100$ phút; kết quả đúng là $%s$ phút.' % mins)
    ]
    l2 = [
        ('\\True $\\dfrac{%s}{%s}\\text{ ha}$ bằng $%s\\text{ m}^2$' % (m2, n2, sqm),
         'Đúng. $1\\text{ ha} = 10\\,000\\text{ m}^2$ nên $\\dfrac{%s}{%s}\\text{ ha} = 10\\,000 \\cdot \\dfrac{%s}{%s} = %s\\text{ m}^2$.' % (m2, n2, m2, n2, sqm)),
        ('$\\dfrac{%s}{%s}\\text{ ha}$ bằng $%s\\text{ m}^2$' % (m2, n2, sqm // 10),
         'Sai. $1\\text{ ha} = 10\\,000\\text{ m}^2$ nên kết quả đúng là $%s\\text{ m}^2$.' % sqm)
    ]
    l3 = [
        ('\\True $\\dfrac{%s}{%s}$ tấn bằng $%s\\text{ kg}$' % (m3, n3, kgs),
         'Đúng. $1$ tấn $= 1\\,000\\text{ kg}$ nên $\\dfrac{%s}{%s}$ tấn $= 1\\,000 \\cdot \\dfrac{%s}{%s} = %s\\text{ kg}$.' % (m3, n3, m3, n3, kgs)),
        ('$\\dfrac{%s}{%s}$ tấn bằng $%s\\text{ kg}$' % (m3, n3, kgs // 10),
         'Sai. $1$ tấn $= 1\\,000\\text{ kg}$ nên $\\dfrac{%s}{%s}$ tấn $= %s\\text{ kg}$.' % (m3, n3, kgs))
    ]
    m4 = random.choice([2, 3, 4])
    n4 = random.choice([5, 6, 10])
    while math.gcd(m4, n4) != 1:
        n4 = random.choice([5, 6, 10, 12])
    L = 30
    val4 = Fraction(L * m4, n4)
    l4 = [
        ('\\True $\\dfrac{%s}{%s}$ của $%s\\text{ m}$ bằng $%s\\text{ m}$' % (m4, n4, L, _fmt_frac(val4)),
         'Đúng. $%s \\cdot \\dfrac{%s}{%s} = %s\\text{ m}$.' % (L, m4, n4, _fmt_frac(val4))),
        ('$\\dfrac{%s}{%s}$ của $%s\\text{ m}$ bằng $%s\\text{ m}$' % (m4, n4, L, _fmt_frac(Fraction(L * n4, m4))),
         'Sai. Kết quả đúng là $%s \\cdot \\dfrac{%s}{%s} = %s\\text{ m}$.' % (L, m4, n4, _fmt_frac(val4)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
