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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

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

def bt_dang7_p2_b4_c6_ds6(self):
    # Dạng 7: Kiểm tra tính đúng sai của các đẳng thức về tính chất nhân và chia phân số
    f1 = Fraction(random.choice([2, 3, 5]), random.choice([7, 11]))
    f2 = Fraction(random.choice([1, 3, 4]), random.choice([5, 9]))
    f3 = Fraction(random.choice([2, 5]), random.choice([3, 7]))
    while f1 == f2 or f2 == f3 or f1 == f3:
        f2 = Fraction(random.choice([1, 3, 4]), random.choice([5, 9]))
        f3 = Fraction(random.choice([2, 5]), random.choice([3, 7]))

    t1, t2, t3 = _fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f3)
    noidungcauhoi = ('Xét tính đúng, sai của các khẳng định sau về tính chất phép nhân và phép chia các phân số:')

    l1 = [
        ('\\True $%s : \\left(%s : %s\\right) \\neq \\left(%s : %s\\right) : %s$' % (t1, t2, t3, t1, t2, t3),
         'Đúng. Phép chia phân số không có tính chất kết hợp: vế trái là $%s$, vế phải là $%s$.' % (_fmt_frac(f1 / (f2 / f3)), _fmt_frac((f1 / f2) / f3))),
        ('$%s : %s = %s : %s$' % (t1, t2, t2, t1),
         'Sai. Phép chia không có tính giao hoán: $%s \\neq %s$.' % (_fmt_frac(f1 / f2), _fmt_frac(f2 / f1)))
    ]
    l2 = [
        ('\\True $\\left(%s + %s\\right) : %s = %s : %s + %s : %s$' % (t1, t2, t3, t1, t3, t2, t3),
         'Đúng. Chia một tổng cho $%s$ chính là nhân tổng đó với $%s$, áp dụng tính chất phân phối ta được hai vế bằng nhau và đều bằng $%s$.' % (t3, _fmt_frac(Fraction(1) / f3), _fmt_frac((f1 + f2) / f3))),
        ('$%s : \\left(%s + %s\\right) = %s : %s + %s : %s$' % (t1, t2, t3, t1, t2, t1, t3),
         'Sai. Không có tính chất phân phối của phép chia bên trái đối với phép cộng: vế trái là $%s$ còn vế phải là $%s$.' % (_fmt_frac(f1 / (f2 + f3)), _fmt_frac(f1 / f2 + f1 / f3)))
    ]
    l3 = [
        ('\\True $%s \\cdot \\left(%s - %s\\right) = %s \\cdot %s - %s \\cdot %s$' % (t1, t2, t3, t1, t2, t1, t3),
         'Đúng. Đây là tính chất phân phối của phép nhân đối với phép trừ.'),
        ('$%s \\cdot \\left(%s \\cdot %s\\right) = \\left(%s \\cdot %s\\right) + \\left(%s \\cdot %s\\right)$' % (t1, t2, t3, t1, t2, t1, t3),
         'Sai. Trong ngoặc là phép nhân $%s \\cdot %s$ chứ không phải phép cộng.' % (t2, t3))
    ]
    l4 = [
        ('\\True Mọi phân số khác $0$ khi chia cho chính nó đều có thương bằng $1$',
         'Đúng. Với mọi $\\dfrac{a}{b} \\neq 0$, ta có $\\dfrac{a}{b} : \\dfrac{a}{b} = \\dfrac{a}{b} \\cdot \\dfrac{b}{a} = 1$.'),
        ('Với mọi phân số $\\dfrac{a}{b} \\neq 0$, ta luôn có $1 : \\dfrac{a}{b} = \\dfrac{a}{b}$',
         'Sai. $1 : \\dfrac{a}{b} = 1 \\cdot \\dfrac{b}{a} = \\dfrac{b}{a}$ là phân số nghịch đảo của $\\dfrac{a}{b}$.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
