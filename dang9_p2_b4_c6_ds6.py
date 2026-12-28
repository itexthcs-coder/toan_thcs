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

def bt_dang9_p2_b4_c6_ds6(self):
    # Dạng 9: Phân tích bài toán tìm phân số x kết hợp cộng/trừ và nhân/chia
    while True:
        fa = Fraction(random.choice([2, 3, 4, 5]), random.choice([3, 5, 7, 9]))
        fc = Fraction(random.choice([1, 2, 3]), random.choice([4, 5, 6]))
        fe = Fraction(random.choice([3, 5, 7]), random.choice([4, 6, 8]))
        if fa.denominator > 1 and fc.denominator > 1 and fe.denominator > 1 and fc != fe:
            break

    mode = random.choice(['mul', 'div'])
    ta, tc, te = _fmt_frac(fa), _fmt_frac(fc), _fmt_frac(fe)
    if mode == 'mul':
        eq = 'x \\cdot %s + %s = %s' % (ta, tc, te)
        rhs1 = fe - fc
        x_val = rhs1 / fa
        step1_txt = 'x \\cdot %s = %s' % (ta, _fmt_frac(rhs1))
        wrong_rhs1 = fe + fc
        step1_giai = '$x \\cdot %s = %s - %s = %s$.' % (ta, te, tc, _fmt_frac(rhs1))
        step2_giai = '$x = %s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(rhs1), ta, _fmt_frac(rhs1), _fmt_frac(Fraction(1) / fa), _fmt_frac(x_val))
    else:
        eq = '%s : x - %s = %s' % (ta, tc, te)
        rhs1 = fe + fc
        x_val = fa / rhs1
        step1_txt = '%s : x = %s' % (ta, _fmt_frac(rhs1))
        wrong_rhs1 = fe - fc
        step1_giai = '$%s : x = %s + %s = %s$.' % (ta, te, tc, _fmt_frac(rhs1))
        step2_giai = '$x = %s : %s = %s \\cdot %s = %s$.' % (ta, _fmt_frac(rhs1), ta, _fmt_frac(Fraction(1) / rhs1), _fmt_frac(x_val))

    noidungcauhoi = ('Cho bài toán tìm phân số $x$, biết $%s$. Xét tính đúng, sai của các khẳng định sau:' % eq)

    l1 = [
        ('\\True Sau bước chuyển vế đầu tiên, ta thu được đẳng thức $%s$' % step1_txt,
         'Đúng. %s' % step1_giai),
        ('Sau bước chuyển vế đầu tiên, vế phải bằng $%s$' % _fmt_frac(wrong_rhs1),
         'Sai. %s' % step1_giai)
    ]
    l2 = [
        ('\\True Giá trị của phân số $x$ cần tìm là $%s$' % _fmt_frac(x_val),
         'Đúng. %s' % step2_giai),
        ('Giá trị của phân số $x$ cần tìm là $%s$' % _fmt_frac(Fraction(1) / x_val),
         'Sai. Kết quả tìm được là $x = %s$.' % _fmt_frac(x_val))
    ]
    l3 = [
        ('\\True Phân số nghịch đảo của $x$ bằng $%s$' % _fmt_frac(Fraction(1) / x_val),
         'Đúng. Vì $x = %s$ nên phân số nghịch đảo của $x$ là $%s$.' % (_fmt_frac(x_val), _fmt_frac(Fraction(1) / x_val))),
        ('Số đối của $x$ bằng $%s$' % _fmt_frac(x_val + Fraction(1, 2)),
         'Sai. Số đối của $x = %s$ là $%s$.' % (_fmt_frac(x_val), _fmt_frac(-x_val)))
    ]
    l4 = [
        ('\\True Nếu giữ nguyên $%s$ và tăng vế phải thêm $1$ thì giá trị $x$ %s' % (
            'thừa số và số hạng' if mode == 'mul' else 'số bị chia và số trừ',
            'tăng thêm %s' % _fmt_frac(Fraction(1) / fa) if mode == 'mul' else 'giảm đi'
         ),
         'Đúng. %s' % (
            'Khi vế phải tăng $1$, $x \\cdot %s$ tăng $1$ nên $x$ tăng thêm $1 : %s = %s$.' % (ta, ta, _fmt_frac(Fraction(1) / fa))
            if mode == 'mul' else
            'Vì $%s > 0$, khi thương $%s : x$ tăng lên thì số chia $x$ phải nhỏ đi (cả hai trường hợp $x > 0$).' % (ta, ta)
         )),
        ('Giá trị của $x$ thỏa mãn $|x| > 10$',
         'Sai. $|x| = %s < 10$.' % _fmt_frac(abs(x_val)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
