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

def bt_dang6_p2_b4_c6_ds6(self):
    # Dạng 6: Phân tích tính hợp lý biểu thức dùng tính chất phân phối của phép nhân
    while True:
        a = random.choice([-7, -5, 5, 7, 9])
        b = random.choice([11, 13, 17, 19])
        if math.gcd(abs(a), b) != 1:
            continue
        p = random.choice([7, 9, 11, 13])
        m = random.choice([i for i in range(4, 15) if math.gcd(i, p) == 1])
        n = random.choice([i for i in range(2, 12) if math.gcd(i, p) == 1 and i != m])
        s = random.choice([-1, 1, 2])
        k = s * p - (m - n)
        if k > 0 and k < 25 and k != m and k != n and math.gcd(k, p) == 1:
            break

    fa = Fraction(a, b)
    fm = Fraction(m, p)
    fn = Fraction(n, p)
    fk = Fraction(k, p)
    inner = fm - fn + fk
    ans = fa * inner

    noidungcauhoi = ('Cho biểu thức $A = %s \\cdot %s - %s \\cdot %s + %s \\cdot %s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(fa), _fmt_frac(fm), _fmt_frac(fa), _fmt_frac(fn), _fmt_frac(fa), _fmt_frac(fk)
    ))

    l1 = [
        ('\\True Áp dụng tính chất phân phối, ta viết được $A = %s \\cdot \\left(%s - %s + %s\\right)$' % (_fmt_frac(fa), _fmt_frac(fm), _fmt_frac(fn), _fmt_frac(fk)),
         'Đúng. Đặt thừa số chung $%s$ ra ngoài ngoặc theo tính chất phân phối của phép nhân đối với phép cộng, trừ.' % _fmt_frac(fa)),
        ('Áp dụng tính chất phân phối, ta viết được $A = %s \\cdot \\left(%s + %s + %s\\right)$' % (_fmt_frac(fa), _fmt_frac(fm), _fmt_frac(fn), _fmt_frac(fk)),
         'Sai. Trước tích thứ hai là dấu trừ nên trong ngoặc phải là $- %s$.' % _fmt_frac(fn))
    ]
    l2 = [
        ('\\True Giá trị biểu thức trong ngoặc $%s - %s + %s$ bằng $%s$' % (_fmt_frac(fm), _fmt_frac(fn), _fmt_frac(fk), _fmt_frac(inner)),
         'Đúng. $%s - %s + %s = \\dfrac{%s - %s + %s}{%s} = %s$.' % (_fmt_frac(fm), _fmt_frac(fn), _fmt_frac(fk), m, n, k, p, _fmt_frac(inner))),
        ('Giá trị biểu thức trong ngoặc bằng $%s$' % _fmt_frac(fm + fn + fk),
         'Sai. Kết quả trong ngoặc là $\\dfrac{%s - %s + %s}{%s} = %s$.' % (m, n, k, p, _fmt_frac(inner)))
    ]
    l3 = [
        ('\\True Giá trị cuối cùng của biểu thức $A$ là $%s$' % _fmt_frac(ans),
         'Đúng. $A = %s \\cdot %s = %s$.' % (_fmt_frac(fa), _fmt_int_op(int(inner)), _fmt_frac(ans))),
        ('Giá trị cuối cùng của biểu thức $A$ bằng $%s$' % _fmt_frac(-ans),
         'Sai. Tính đúng được $A = %s$.' % _fmt_frac(ans))
    ]
    l4 = [
        ('\\True Phân số nghịch đảo của $A$ là $%s$' % _fmt_frac(Fraction(1) / ans),
         'Đúng. Nghịch đảo của $%s$ là $%s$.' % (_fmt_frac(ans), _fmt_frac(Fraction(1) / ans))),
        ('Giá trị $A$ là một số nguyên',
         'Sai. Vì $%s$ có mẫu số bằng $%s > 1$ nên không phải số nguyên.' % (_fmt_frac(ans), ans.denominator))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
