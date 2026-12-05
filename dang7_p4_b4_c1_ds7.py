# -*- coding: utf-8 -*-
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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.10f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, sp.Rational):
        if val.q == 1:
            return str(val.p)
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.p), val.q)
        return '\\dfrac{%s}{%s}' % (val.p, val.q)
    return str(val)

def fmt_honso(val):
    p, q = val.p, val.q
    if q == 1:
        return str(p)
    sign = '-' if p < 0 else ''
    ap = abs(p)
    whole = ap // q
    rem = ap % q
    if whole == 0:
        return '%s\\dfrac{%s}{%s}' % (sign, rem, q)
    return '%s%s\\dfrac{%s}{%s}' % (sign, whole, rem, q)

def fmt_paren(s):
    if s.startswith('-'):
        return '\\left(%s\\right)' % s
    return s

def bt_dang7_p4_b4_c1_ds7(self):
    # Dạng 7: Rút gọn và tính giá trị biểu thức phân số chứa lũy thừa
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([0, 1, 2])
        p4 = 6 + k
        p9 = 5 + k
        p6_num = 9 + 2 * k
        p8 = 4 + k
        p3_den = 12 + 2 * k
        p6_den = 11 + 2 * k

        # 4^p4 * 9^p9 = 2^(12+2k) * 3^(10+2k)
        # 6^p6_num * 120 = 2^(9+2k) * 3^(9+2k) * 2^3 * 3 * 5 = 2^(12+2k) * 3^(10+2k) * 5
        # Tu so = 2^(12+2k) * 3^(10+2k) * (1 + 5) = 6 * 2^(12+2k) * 3^(10+2k) = 2^(13+2k) * 3^(11+2k)
        # Mau so = 8^p8 * 3^p3_den - 6^p6_den = 2^(12+3k) * 3^(12+2k) - 2^(11+2k) * 3^(11+2k)
        # Để mau rut gon dep, chon p8 sao cho 3*p8 = 12 + 2k -> k = 0 -> p8 = 4
        p4, p9, p6_num, p8, p3_den, p6_den = 6, 5, 9, 4, 12, 11
        heso = random.choice([120, 24, 72])
        if heso == 120:
            # 120 = 2^3 * 3 * 5 -> tu = 2^12 * 3^10 * (1 + 5) = 2^13 * 3^11
            # mau = 2^12 * 3^12 - 2^11 * 3^11 = 2^11 * 3^11 * (6 - 1) = 5 * 2^11 * 3^11
            # ans = 4/5
            tu_str = '2^{12} \\cdot 3^{10} + 2^9 \\cdot 3^9 \\cdot 2^3 \\cdot 3 \\cdot 5'
            tu_fact = '2^{12} \\cdot 3^{10} \\cdot (1 + 5) = 2^{12} \\cdot 3^{10} \\cdot 6 = 2^{13} \\cdot 3^{11}'
            ans = sp.Rational(4, 5)
        elif heso == 24:
            # 24 = 2^3 * 3 -> tu = 2^12 * 3^10 * (1 + 1) = 2^13 * 3^10
            # ans = 4 / (3 * 5) = 4/15
            tu_str = '2^{12} \\cdot 3^{10} + 2^9 \\cdot 3^9 \\cdot 2^3 \\cdot 3'
            tu_fact = '2^{12} \\cdot 3^{10} \\cdot (1 + 1) = 2^{13} \\cdot 3^{10}'
            ans = sp.Rational(4, 15)
        else:
            # 72 = 2^3 * 3^2 -> tu = 2^12 * 3^10 * (1 + 3) = 2^14 * 3^10
            # ans = 8 / 15
            tu_str = '2^{12} \\cdot 3^{10} + 2^9 \\cdot 3^9 \\cdot 2^3 \\cdot 3^2'
            tu_fact = '2^{12} \\cdot 3^{10} \\cdot (1 + 3) = 2^{14} \\cdot 3^{10}'
            ans = sp.Rational(8, 15)

        noidungcauhoi = ('''Rút gọn rồi tính giá trị của biểu thức:\\\\
$$G = \\dfrac{4^6 \\cdot 9^5 + 6^9 \\cdot %s}{8^4 \\cdot 3^{12} - 6^{11}}$$'''
                         % heso)

        loigiai = ('''Phân tích các cơ số ra thừa số nguyên tố rồi đặt thừa số chung ở cả tử và mẫu:\\\\
\\begin{aligned}
G &= \\dfrac{(2^2)^6 \\cdot (3^2)^5 + (2 \\cdot 3)^9 \\cdot %s}{(2^3)^4 \\cdot 3^{12} - (2 \\cdot 3)^{11}} \\\\
&= \\dfrac{%s}{2^{12} \\cdot 3^{12} - 2^{11} \\cdot 3^{11}} \\\\
&= \\dfrac{%s}{2^{11} \\cdot 3^{11} \\cdot (2 \\cdot 3 - 1)} \\\\
&= \\dfrac{%s}{5 \\cdot 2^{11} \\cdot 3^{11}} \\\\
&= %s.
\\end{aligned}'''
                   % (heso, tu_str, tu_fact, tu_fact.split('= ')[-1], fmt_vn(ans)))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
