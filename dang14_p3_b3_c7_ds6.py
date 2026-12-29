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


def _fmt_int_sep(n):
    s = str(abs(int(n)))
    if len(s) >= 4:
        parts = []
        while s:
            parts.append(s[-3:])
            s = s[:-3]
        out = '\\,'.join(reversed(parts))
    else:
        out = s
    if n < 0:
        return '-' + out
    return out


def _fmt_dec_exact(val):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    if '.' in s:
        ip, fp = s.split('.')
        return _fmt_int_sep(int(ip)) + ',' + fp if not ip.startswith('-') else '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(s))


def _fmt_dec_fixed(val, places):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    if places <= 0:
        return _fmt_int_sep(int(d))
    s = format(d, '.%df' % places)
    ip, fp = s.split('.')
    if ip == '-0' and Decimal(s) == 0:
        ip = '0'
    if ip.startswith('-'):
        return '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(ip)) + ',' + fp


def _round_dec(d, q_str):
    q = Decimal(q_str)
    res = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if d < 0 and res != 0:
        res = -res
    return res


def _p3_ans_dec(d, places=None):
    if places is None or places == 0:
        iv = int(d)
        if -999 <= iv <= 9999:
            return str(iv)
        return None
    s = format(d, '.%df' % places)
    if s.startswith('-0') and Decimal(s) == 0:
        s = s[1:]
    val = Decimal(s)
    if val < Decimal('-9.9') or val > Decimal('9.99'):
        return None
    s_vi = s.replace('.', ',')
    if len(s_vi) > 4:
        return None
    return s_vi


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang14_p3_b3_c7_ds6(self):
    # Dạng 14: Đếm số các số tự nhiên nằm giữa hai kết quả làm tròn của hai biểu thức
    while True:
        a1 = Decimal('%d.%d' % (randint(3, 7), randint(1, 9)))
        a2 = Decimal('%d.%d' % (randint(2, 5), randint(1, 9)))
        b1 = Decimal('%d.%d' % (randint(85, 165), randint(1, 9)))
        b2 = Decimal('%d.%d' % (randint(1, 2), randint(1, 9)))
        A = a1 * a2
        B = b1 / b2
        rA = int(_round_dec(A, '1'))
        rB = int(_round_dec(B, '1'))
        if rB - rA >= 5:
            cnt = rB - rA - 1
            kq_str = _p3_ans_dec(Decimal(cnt), 0)
            if kq_str is not None:
                break

    sa1, sa2, sb1, sb2 = _fmt_dec_fixed(a1, 1), _fmt_dec_fixed(a2, 1), _fmt_dec_fixed(b1, 1), _fmt_dec_fixed(b2, 1)
    noidungcauhoi = ('Gọi $a$ là kết quả làm tròn đến hàng đơn vị của tích $%s \\cdot %s$ và $b$ là kết quả làm tròn đến hàng đơn vị của thương $%s : %s$. Có bao nhiêu số tự nhiên $n$ thỏa mãn $a < n < b$?' % (sa1, sa2, sb1, sb2))
    loigiai = (
        'Ta có $%s \\cdot %s = %s$, làm tròn đến hàng đơn vị được $a = %d$.\\\\'
        'Ta có $%s : %s = %s\\ldots$, làm tròn đến hàng đơn vị được $b = %d$.\\\\'
        'Các số tự nhiên $n$ thỏa mãn $%d < n < %d$ là từ $%d$ đến $%d$, nên có $%d - %d - 1 = %s$ (số).'
    ) % (sa1, sa2, _fmt_dec_exact(A), rA, sb1, sb2, _fmt_dec_fixed(B, 3), rB, rA, rB, rA + 1, rB - 1, rB, rA, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
