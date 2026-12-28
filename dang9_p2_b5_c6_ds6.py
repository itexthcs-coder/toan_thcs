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

def bt_dang9_p2_b5_c6_ds6(self):
    # Dạng 9: Tìm quy luật dãy phân số bằng cách quy đồng mẫu số (mở rộng Bài 6.49)
    # Use classic arithmetic progression in numerator over common denominator M = 40 or 60 or 30!
    M = random.choice([30, 40, 60])
    step = random.choice([-3, -4, -6])
    u1 = random.choice([5, 6, 8, 9])
    # Terms: u1/M, (u1+step)/M, (u1+2*step)/M, (u1+3*step)/M, next: u5=(u1+4*step)/M, u6=(u1+5*step)/M
    while True:
        u1 = random.choice([5, 6, 8, 9, 10])
        step = random.choice([-3, -4, -5])
        nums = [u1 + i * step for i in range(6)]
        fracs = [Fraction(v, M) for v in nums]
        # Make sure the first 4 fractions show different denominators after reduction so quy đồng is meaningful!
        dens = [f.denominator for f in fracs[:4]]
        if len(set(dens)) >= 3 and math.lcm(*dens) == M:
            break

    seq_tex = ';\\;'.join(_fmt_frac(f) for f in fracs[:4])
    noidungcauhoi = ('Cho dãy phân số sắp xếp theo quy luật: $%s;\\;\\ldots$. Xét tính đúng, sai của các khẳng định sau:' % seq_tex)

    l1 = [
        ('\\True Mẫu số chung nhỏ nhất dương của bốn phân số đầu tiên là $%s$' % M,
         'Đúng. Các mẫu số là $%s$, có $\\text{BCNN} = %s$.' % (', '.join(str(d) for d in dens), M)),
        ('Mẫu số chung nhỏ nhất của bốn phân số đầu tiên là $%s$' % (M // 2),
         'Sai. $\\text{BCNN}(%s) = %s$.' % (', '.join(str(d) for d in dens), M))
    ]
    l2 = [
        ('\\True Sau khi quy đồng mẫu chung $%s$, bốn phân số đầu lần lượt có tử số là $%s, %s, %s, %s$' % (M, nums[0], nums[1], nums[2], nums[3]),
         'Đúng. Quy đồng về mẫu $%s$ ta được $\\dfrac{%s}{%s};\\;\\dfrac{%s}{%s};\\;\\dfrac{%s}{%s};\\;\\dfrac{%s}{%s}$.' % (M, nums[0], M, nums[1], M, nums[2], M, nums[3], M)),
        ('Sau khi quy đồng mẫu chung $%s$, tử số các phân số tăng dần thêm $%s$' % (M, abs(step)),
         'Sai. Tử số giảm dần (mỗi số hạng sau bằng số hạng trước cộng thêm $%s$).' % step)
    ]
    l3 = [
        ('\\True Quy luật của dãy là: mỗi phân số kể từ số hạng thứ hai bằng phân số đứng ngay trước cộng thêm $\\dfrac{%s}{%s}$' % (step, M),
         'Đúng. Hiệu hai số hạng liên tiếp luôn bằng $\\dfrac{%s}{%s}$.' % (step, M)),
        ('Phân số thứ năm trong dãy (kết quả tối giản) là $%s$' % _fmt_frac(fracs[5]),
         'Sai. Phân số thứ năm là $\\dfrac{%s}{%s} = %s$.' % (nums[4], M, _fmt_frac(fracs[4])))
    ]
    l4 = [
        ('\\True Hai phân số kế tiếp (viết tối giản) của dãy lần lượt là $%s$ và $%s$' % (_fmt_frac(fracs[4]), _fmt_frac(fracs[5])),
         'Đúng. Hai số hạng tiếp theo có tử là $%s$ và $%s$ trên mẫu $%s$, rút gọn được $%s$ và $%s$.' % (nums[4], nums[5], M, _fmt_frac(fracs[4]), _fmt_frac(fracs[5]))),
        ('Trong bốn phân số đầu tiên, phân số nhỏ nhất là $%s$' % _fmt_frac(fracs[0]),
         'Sai. Vì tử số giảm dần nên $%s$ là phân số lớn nhất trong bốn phân số đầu.' % _fmt_frac(fracs[0]))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
