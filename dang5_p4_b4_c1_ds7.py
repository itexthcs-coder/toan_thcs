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

def bt_dang5_p4_b4_c1_ds7(self):
    # Dạng 5: Tính hợp lí vận dụng tính chất phân phối (đặt thừa số chung)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        dec_part = random.choice([Decimal('0.75'), Decimal('0.25'), Decimal('0.5')])
        n1 = random.randint(2, 6)
        n2 = n1 + random.choice([8, 9, 10, 12])
        a_dec = Decimal(n1) + dec_part
        b_rat = sp.Rational(n2) + sp.Rational(str(dec_part))
        c_frac = random.choice([sp.Rational(-5, 9), sp.Rational(-7, 8), sp.Rational(-3, 10), sp.Rational(-4, 11)])
        base_d = random.choice([Decimal('-0.5'), Decimal('-0.25'), Decimal('-0.2')])
        exp_d = 3
        k_d = int((1 / abs(base_d)) ** exp_d)

        diff_ab = sp.Rational(str(a_dec)) - b_rat
        term1 = diff_ab * c_frac
        term2 = (sp.Rational(str(base_d)) ** exp_d) * k_d
        ans = term1 + term2

        noidungcauhoi = ('''Tính giá trị biểu thức sau bằng cách hợp lí nhất:\\\\
$$E = %s \\cdot %s - %s \\cdot %s + (%s)^%s \\cdot %s$$'''
                         % (fmt_vn(a_dec), fmt_paren(fmt_vn(c_frac)), fmt_honso(b_rat), fmt_paren(fmt_vn(c_frac)),
                            fmt_vn(base_d), exp_d, k_d))

        loigiai = ('''Đổi hỗn số ra số thập phân và áp dụng tính chất phân phối của phép nhân đối với phép trừ:\\\\
\\begin{aligned}
E &= %s \\cdot %s - %s \\cdot %s + %s \\cdot %s \\\\
&= \\left(%s - %s\\right) \\cdot %s + (%s) \\\\
&= (%s) \\cdot %s - 1 \\\\
&= %s - 1 \\\\
&= %s.
\\end{aligned}'''
                   % (fmt_vn(a_dec), fmt_paren(fmt_vn(c_frac)), fmt_vn(Decimal(str(float(b_rat)))), fmt_paren(fmt_vn(c_frac)),
                      fmt_paren(fmt_vn(sp.Rational(str(base_d)) ** exp_d)), k_d,
                      fmt_vn(a_dec), fmt_vn(Decimal(str(float(b_rat)))), fmt_paren(fmt_vn(c_frac)), fmt_vn(term2),
                      fmt_vn(diff_ab), fmt_paren(fmt_vn(c_frac)),
                      fmt_vn(term1),
                      fmt_vn(ans)))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
