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

def bt_dang4_p2_b4_c6_ds6(self):
    # Dạng 4: Hoàn thiện bảng tính tích a.b và thương a:b cho ba cặp số (dạng 6.27)
    while True:
        a1 = Fraction(random.choice([3, 5, 7, 9]), random.choice([10, 16, 25]))
        b1 = Fraction(1, 1)
        a2 = Fraction(random.choice([6, 8, 10, 12]), 1)
        b2 = Fraction(random.choice([-9, -7, -5, -3]), random.choice([4, 8, 10]))
        a3 = Fraction(random.choice([-5, -3, -2]), random.choice([4, 6, 8]))
        b3 = Fraction(random.choice([2, 3, 4]), 1)
        if a1.denominator > 1 and b2.denominator > 1 and a3.denominator > 1:
            break

    p1, q1 = a1 * b1, a1 / b1
    p2, q2 = a2 * b2, a2 / b2
    p3, q3 = a3 * b3, a3 / b3

    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        '$a$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
        '$b$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
        '$a \\cdot b$ & $?$ & $?$ & $?$ \\\\ \\hline\n'
        '$a : b$ & $?$ & $?$ & $?$ \\\\ \\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (_fmt_frac(a1), _fmt_frac(a2), _fmt_frac(a3), _fmt_frac(b1), _fmt_frac(b2), _fmt_frac(b3))

    noidungcauhoi = ('Cho bảng giá trị dưới đây. Xét tính đúng, sai của các khẳng định sau khi điền số thích hợp vào các ô dấu $?$:\n%s' % tbl)

    l1 = [
        ('\\True Ở cột thứ nhất, hai giá trị $a \\cdot b$ và $a : b$ bằng nhau và đều bằng $%s$' % _fmt_frac(p1),
         'Đúng. Vì $b = 1$ nên $a \\cdot 1 = a : 1 = %s$.' % _fmt_frac(p1)),
        ('Ở cột thứ nhất, $a \\cdot b = %s$ còn $a : b = %s$' % (_fmt_frac(p1), _fmt_frac(Fraction(1) / p1)),
         'Sai. Chia cho $1$ vẫn giữ nguyên phân số $a$, nên $a : 1 = %s$.' % _fmt_frac(p1))
    ]
    l2 = [
        ('\\True Ở cột thứ hai, tích $a \\cdot b$ bằng $%s$' % _fmt_frac(p2),
         'Đúng. $a \\cdot b = %s \\cdot %s = %s$.' % (_fmt_frac(a2), _fmt_frac(b2), _fmt_frac(p2))),
        ('Ở cột thứ hai, tích $a \\cdot b$ bằng $%s$' % _fmt_frac(-p2),
         'Sai. Tích của số dương với số âm là số âm, kết quả đúng là $%s$.' % _fmt_frac(p2))
    ]
    l3 = [
        ('\\True Ở cột thứ hai, thương $a : b$ bằng $%s$' % _fmt_frac(q2),
         'Đúng. $a : b = %s : %s = %s \\cdot %s = %s$.' % (_fmt_frac(a2), _fmt_frac(b2), _fmt_frac(a2), _fmt_frac(Fraction(1) / b2), _fmt_frac(q2))),
        ('Ở cột thứ hai, thương $a : b$ bằng $%s$' % _fmt_frac(b2 / a2),
         'Sai. Tính đúng thương là $%s : %s = %s$.' % (_fmt_frac(a2), _fmt_frac(b2), _fmt_frac(q2)))
    ]
    l4 = [
        ('\\True Ở cột thứ ba, giá trị của $a \\cdot b$ là $%s$ và giá trị của $a : b$ là $%s$' % (_fmt_frac(p3), _fmt_frac(q3)),
         'Đúng. $%s \\cdot %s = %s$ và $%s : %s = %s$.' % (_fmt_frac(a3), _fmt_frac(b3), _fmt_frac(p3), _fmt_frac(a3), _fmt_frac(b3), _fmt_frac(q3))),
        ('Ở cột thứ ba, $a : b = %s$' % _fmt_frac(p3),
         'Sai. $a : b = %s : %s = %s$.' % (_fmt_frac(a3), _fmt_frac(b3), _fmt_frac(q3)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
