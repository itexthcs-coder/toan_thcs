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

def bt_dang2_p4_b4_c1_ds7(self):
    # Dạng 2: Tính giá trị biểu thức chứa các loại dấu ngoặc (), [], {}
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        f1 = random.choice([sp.Rational(5, 6), sp.Rational(7, 6), sp.Rational(2, 3), sp.Rational(3, 4)])
        d1 = random.choice([Decimal('1.25'), Decimal('1.5'), Decimal('0.75'), Decimal('2.25')])
        f2 = random.choice([sp.Rational(3, 4), sp.Rational(5, 4), sp.Rational(1, 2), sp.Rational(5, 6)])
        d2 = random.choice([Decimal('0.5'), Decimal('0.25'), Decimal('0.2')])
        k = random.choice([4, 6, 8, 12, 16])
        f3 = random.choice([sp.Rational(-3, 2), sp.Rational(-2, 3), sp.Rational(-3, 4), sp.Rational(3, 2)])

        r_d1 = sp.Rational(str(d1))
        r_d2 = sp.Rational(str(d2))
        pow_d2 = r_d2 ** 2
        prod = pow_d2 * k
        in_sq = f2 - prod
        div_res = in_sq / f3
        in_curl = r_d1 + div_res
        ans = f1 - in_curl

        noidungcauhoi = ('''Tính giá trị của biểu thức:\\\\
$$B = %s - \\left\\{ %s + \\left[ %s - (%s)^2 \\cdot %s \\right] : %s \\right\\}$$'''
                         % (fmt_vn(f1), fmt_vn(d1), fmt_vn(f2), fmt_vn(d2), k, fmt_paren(fmt_vn(f3))))

        loigiai = ('''Thực hiện phép tính theo thứ tự ngoặc tròn $(\\ ) \\rightarrow$ ngoặc vuông $[\\ ] \\rightarrow$ ngoặc nhọn $\\{\\ \\}$:\\\\
\\begin{aligned}
B &= %s - \\left\\{ %s + \\left[ %s - %s \\cdot %s \\right] : %s \\right\\} \\\\
&= %s - \\left\\{ %s + \\left[ %s - %s \\right] : %s \\right\\} \\\\
&= %s - \\left\\{ %s + %s : %s \\right\\} \\\\
&= %s - \\left\\{ %s + %s \\right\\} \\\\
&= %s - %s \\\\
&= %s.
\\end{aligned}'''
                   % (fmt_vn(f1), fmt_vn(r_d1), fmt_vn(f2), fmt_vn(pow_d2), k, fmt_paren(fmt_vn(f3)),
                      fmt_vn(f1), fmt_vn(r_d1), fmt_vn(f2), fmt_vn(prod), fmt_paren(fmt_vn(f3)),
                      fmt_vn(f1), fmt_vn(r_d1), fmt_paren(fmt_vn(in_sq)), fmt_paren(fmt_vn(f3)),
                      fmt_vn(f1), fmt_vn(r_d1), fmt_paren(fmt_vn(div_res)),
                      fmt_vn(f1), fmt_paren(fmt_vn(in_curl)),
                      fmt_vn(ans)))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
