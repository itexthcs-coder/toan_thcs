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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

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

def bt_dang4_p3_b4_c6_ds6(self):
    # Dạng 4: Tính hợp lý bằng tính chất phân phối của phép nhân (có số 1 ẩn) -> thập phân hoặc nguyên
    while True:
        a = random.choice([-7, -5, -3, 3, 5, 7, 9])
        b = random.choice([2, 4, 5, 8, 10])
        if math.gcd(abs(a), b) != 1:
            continue
        fa = Fraction(a, b)
        p = random.choice([7, 9, 11, 13])
        m = random.choice([i for i in range(4, 15) if math.gcd(i, p) == 1])
        n = random.choice([i for i in range(2, 12) if math.gcd(i, p) == 1 and i != m])
        # Target inner = m/p + n/p + 1 = k (integer 2 or 3) -> pick n = k*p - p - m
        k = random.choice([2, 3, 4])
        n = (k - 1) * p - m
        if n > 0 and n != m and math.gcd(n, p) == 1:
            res = fa * k
            kq_str = _frac_to_p3_str(res)
            if kq_str is not None:
                break

    fm = Fraction(m, p)
    fn = Fraction(n, p)
    sign_last = random.choice(['+', '-'])
    if sign_last == '-':
        # fa*fm + fa*fn - fa -> inner = (m+n)/p - 1
        inner = fm + fn - 1
        res = fa * inner
        kq_str = _frac_to_p3_str(res)
        # ensure valid even for '-'
        if kq_str is None:
            sign_last = '+'
            inner = fm + fn + 1
            res = fa * inner
            kq_str = _frac_to_p3_str(res)
    else:
        inner = fm + fn + 1

    noidungcauhoi = ('Tính hợp lý giá trị của biểu thức $D = %s \\cdot %s + %s \\cdot %s %s %s$ rồi viết kết quả dưới dạng số nguyên hoặc số thập phân.' % (
        _fmt_frac(fa), _fmt_frac(fm), _fmt_frac(fa), _fmt_frac(fn), sign_last, _fmt_frac(fa)
    ))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = (
        'Viết $%s = %s \\cdot 1$ rồi áp dụng tính chất phân phối của phép nhân đối với phép cộng, trừ:\\\\'
        '$D = %s \\cdot \\left(%s + %s %s 1\\right) = %s \\cdot %s = %s%s$.\\\\'
        'Vậy đáp án là $%s$.'
    ) % (
        _fmt_frac(fa), _fmt_frac(fa),
        _fmt_frac(fa), _fmt_frac(fm), _fmt_frac(fn), sign_last,
        _fmt_frac(fa), _fmt_frac(inner), _fmt_frac(res),
        '' if res.denominator == 1 else (' = ' + kq_str),
        kq_str
    )

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
