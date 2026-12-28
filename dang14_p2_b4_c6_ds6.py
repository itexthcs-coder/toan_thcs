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

def bt_dang14_p2_b4_c6_ds6(self):
    # Dạng 14: Phân tích tích dãy phân số có quy luật rút gọn (telescoping product)
    n = random.choice([8, 9, 10, 12, 15, 20])
    mode = random.choice(['minus', 'plus'])
    if mode == 'minus':
        # (1 - 1/2)*(1 - 1/3)*...*(1 - 1/n) = 1/n
        expr = '\\left(1 - \\dfrac{1}{2}\\right) \\cdot \\left(1 - \\dfrac{1}{3}\\right) \\cdot \\left(1 - \\dfrac{1}{4}\\right) \\cdot \\ldots \\cdot \\left(1 - \\dfrac{1}{%s}\\right)' % n
        f_first = Fraction(1, 2)
        f_last = Fraction(n - 1, n)
        ans = Fraction(1, n)
        chain_tex = '\\dfrac{1}{2} \\cdot \\dfrac{2}{3} \\cdot \\dfrac{3}{4} \\cdot \\ldots \\cdot \\dfrac{%s}{%s}' % (n - 1, n)
        wrong_ans = Fraction(n - 1, n)
    else:
        # (1 + 1/2)*(1 + 1/3)*...*(1 + 1/n) = (n+1)/2
        expr = '\\left(1 + \\dfrac{1}{2}\\right) \\cdot \\left(1 + \\dfrac{1}{3}\\right) \\cdot \\left(1 + \\dfrac{1}{4}\\right) \\cdot \\ldots \\cdot \\left(1 + \\dfrac{1}{%s}\\right)' % n
        f_first = Fraction(3, 2)
        f_last = Fraction(n + 1, n)
        ans = Fraction(n + 1, 2)
        chain_tex = '\\dfrac{3}{2} \\cdot \\dfrac{4}{3} \\cdot \\dfrac{5}{4} \\cdot \\ldots \\cdot \\dfrac{%s}{%s}' % (n + 1, n)
        wrong_ans = Fraction(1, n + 1)

    noidungcauhoi = ('Cho biểu thức tích $P = %s$. Xét tính đúng, sai của các khẳng định sau:' % expr)

    l1 = [
        ('\\True Thừa số đầu tiên sau khi rút gọn bằng $%s$ và thừa số cuối cùng bằng $%s$' % (_fmt_frac(f_first), _fmt_frac(f_last)),
         'Đúng. Rút gọn từng ngoặc đầu và cuối ta được $%s$ và $%s$.' % (_fmt_frac(f_first), _fmt_frac(f_last))),
        ('Thừa số cuối cùng trong ngoặc rút gọn thành $\\dfrac{1}{%s}$' % n,
         'Sai. $1 %s \\dfrac{1}{%s} = %s$.' % ('-' if mode == 'minus' else '+', n, _fmt_frac(f_last)))
    ]
    l2 = [
        ('\\True Biểu thức $P$ viết được dưới dạng $%s$' % chain_tex,
         'Đúng. Thực hiện phép tính trong từng ngoặc ta được tích $P = %s$.' % chain_tex),
        ('Mẫu số của phân số đứng trước luôn bằng $2$ lần tử số của phân số đứng sau',
         'Sai. %s của phân số đứng trước bằng đúng %s của phân số đứng sau nên rút gọn được trực tiếp.' % (
             'Mẫu số' if mode == 'minus' else 'Tử số',
             'tử số' if mode == 'minus' else 'mẫu số'
         ))
    ]
    l3 = [
        ('\\True Sau khi rút gọn các tử và mẫu chung nhau, ta được $P = %s$' % _fmt_frac(ans),
         'Đúng. Giản ước chéo các thừa số giống nhau ở tử và mẫu, còn lại $P = %s$.' % _fmt_frac(ans)),
        ('Giá trị rút gọn của biểu thức $P$ bằng $%s$' % _fmt_frac(wrong_ans),
         'Sai. Kết quả đúng sau khi giản ước liên tiếp là $P = %s$.' % _fmt_frac(ans))
    ]
    l4 = [
        ('\\True Phân số nghịch đảo của $P$ là $%s$' % _fmt_frac(Fraction(1) / ans),
         'Đúng. Vì $P = %s$ nên phân số nghịch đảo của $P$ là $%s$.' % (_fmt_frac(ans), _fmt_frac(Fraction(1) / ans))),
        ('Giá trị của $P$ chia cho $%s$ bằng $%s$' % (_fmt_frac(f_first), _fmt_frac(ans * f_first)),
         'Sai. $P : %s = %s$.' % (_fmt_frac(f_first), _fmt_frac(ans / f_first)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
