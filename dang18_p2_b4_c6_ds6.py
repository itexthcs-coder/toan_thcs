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

def bt_dang18_p2_b4_c6_ds6(self):
    # Dạng 18 (Ứng dụng): Bài toán công thức làm bánh và chia tỉ lệ nguyên liệu (Vận dụng 2)
    while True:
        n1 = random.choice([6, 8, 9, 10, 12])
        sugar_num = random.choice([3, 4, 5, 7])
        sugar_den = random.choice([4, 5, 6])
        if math.gcd(sugar_num, sugar_den) != 1:
            continue
        sugar = Fraction(sugar_num, sugar_den)
        one_sugar = sugar / n1
        n2 = random.choice([i for i in [4, 6, 8, 9, 15] if i != n1])
        need_sugar = one_sugar * n2
        flour = Fraction(random.choice([3, 4, 5]), random.choice([2, 4, 5]))
        if flour.denominator > 1 and flour != sugar and need_sugar.denominator > 1:
            break

    M = random.choice([2, 3, 4])
    max_cakes = M // one_sugar
    need_flour = (flour / n1) * n2

    noidungcauhoi = ('Theo một công thức làm bánh, để làm $%s$ chiếc bánh cùng loại cần dùng $%s$ cốc đường và $%s\\text{ kg}$ bột mì. Xét tính đúng, sai của các khẳng định sau:' % (
        n1, _fmt_frac(sugar), _fmt_frac(flour)
    ))

    l1 = [
        ('\\True Lượng đường trung bình để làm $1$ chiếc bánh là $%s$ cốc' % _fmt_frac(one_sugar),
         'Đúng. Làm $1$ chiếc bánh cần $%s : %s = %s$ cốc đường.' % (_fmt_frac(sugar), n1, _fmt_frac(one_sugar))),
        ('Lượng đường để làm $1$ chiếc bánh là $%s$ cốc' % _fmt_frac(sugar * n1),
         'Sai. Phải lấy $%s$ chia cho $%s$, được $%s$ cốc.' % (_fmt_frac(sugar), n1, _fmt_frac(one_sugar)))
    ]
    l2 = [
        ('\\True Để làm $%s$ chiếc bánh như vậy cần $%s$ cốc đường' % (n2, _fmt_frac(need_sugar)),
         'Đúng. Số cốc đường cần là $%s \\cdot %s = %s$ cốc.' % (_fmt_frac(one_sugar), n2, _fmt_frac(need_sugar))),
        ('Để làm $%s$ chiếc bánh như vậy cần $%s$ cốc đường' % (n2, _fmt_frac((sugar / n2) * n1)),
         'Sai. Số cốc đường cần là $%s : %s \\cdot %s = %s$ cốc.' % (_fmt_frac(sugar), n1, n2, _fmt_frac(need_sugar)))
    ]
    l3 = [
        ('\\True Lượng bột mì cần thiết để làm $%s$ chiếc bánh là $%s\\text{ kg}$' % (n2, _fmt_frac(need_flour)),
         'Đúng. Lượng bột mì cần là $\\left(%s : %s\\right) \\cdot %s = %s\\text{ kg}$.' % (_fmt_frac(flour), n1, n2, _fmt_frac(need_flour))),
        ('Nếu muốn làm $%s$ chiếc bánh thì cần gấp $2$ lần lượng bột mì ban đầu' % n2,
         'Sai. Tỉ lệ số bánh là $\\dfrac{%s}{%s} = %s \\neq 2$.' % (n2, n1, _fmt_frac(Fraction(n2, n1))))
    ]
    l4 = [
        ('\\True Với $%s$ cốc đường, có thể làm được nhiều nhất $%s$ chiếc bánh theo đúng công thức' % (M, max_cakes),
         'Đúng. Ta có $%s : %s = %s$, nên làm được nhiều nhất $%s$ chiếc bánh.' % (M, _fmt_frac(one_sugar), _fmt_frac(Fraction(M) / one_sugar), max_cakes)),
        ('Tổng lượng đường và bột để làm $%s$ chiếc bánh tính theo đơn vị chung cốc và kg là hợp lệ' % n2,
         'Sai. Đường đo bằng cốc còn bột đo bằng kg (khác đơn vị đo) nên không cộng trực tiếp hai số đó.')
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
