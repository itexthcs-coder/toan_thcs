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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _frac_to_p3_str(f):
    f = Fraction(f)
    if f.denominator == 1:
        if -999 <= f.numerator <= 9999:
            return str(f.numerator)
        return None
    d = f.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1:
        return None
    dec = Decimal(f.numerator) / Decimal(f.denominator)
    s = format(dec.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    s_vi = s.replace('.', ',')
    if len(s_vi) > 4:
        return None
    val = float(f)
    if not (-9.9 <= val <= 9.99):
        return None
    return s_vi

def bt_dang10_p3_b5_c6_ds6(self):
    # Dạng 10: Tìm số nguyên x lớn nhất (hoặc nhỏ nhất) thỏa mãn bất đẳng thức tổng hai giá trị phân số
    while True:
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([3, 5, 7]))
        a1 = random.choice([-25, -18, -14, 14, 18, 25])
        f2 = Fraction(random.choice([1, 2, 3]), random.choice([4, 5, 6]))
        a2 = random.choice([9, 11, 13, 17])
        bound = a1 * f1 + a2 * f2
        if bound.denominator > 1:
            break

    mode = random.choice(['max', 'min'])
    if mode == 'max':
        x_ans = math.ceil(bound) - 1
        rel = '<'
        ask = 'lớn nhất'
    else:
        x_ans = math.floor(bound) + 1
        rel = '>'
        ask = 'nhỏ nhất'

    kq_str = str(x_ans)
    v1 = a1 * f1
    v2 = a2 * f2
    noidungcauhoi = ('Tìm số nguyên $x$ %s thỏa mãn $x %s \\left(\\dfrac{%s}{%s} \\text{ của } %s\\right) + \\left(\\dfrac{%s}{%s} \\text{ của } %s\\right)$.' % (
        ask, rel, f1.numerator, f1.denominator, a1, f2.numerator, f2.denominator, a2
    ))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = (
        'Tính hai giá trị phân số ở vế phải:\\\\'
        '$\\dfrac{%s}{%s}$ của $%s$ là $%s \\cdot %s = %s$;\\\\'
        '$\\dfrac{%s}{%s}$ của $%s$ là $%s \\cdot %s = %s$.\\\\'
        'Tổng vế phải bằng $%s + %s = %s$.\\\\'
        'Vì $x %s %s$ và $x \\in \\mathbb{Z}$ nên giá trị nguyên %s là $x = %s$.'
    ) % (
        f1.numerator, f1.denominator, a1, _fmt_int_op(a1), _fmt_frac(f1), _fmt_frac(v1),
        f2.numerator, f2.denominator, a2, a2, _fmt_frac(f2), _fmt_frac(v2),
        _fmt_frac(v1), _fmt_frac(v2), _fmt_frac(bound),
        rel, _fmt_frac(bound), ask, kq_str
    )

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
