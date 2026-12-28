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


def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang9_p3_b1_c7_ds6(self):
    # Dạng 9: Tìm chữ số a lớn nhất (hoặc nhỏ nhất) để -k,a7 > -m/20 (hoặc <)
    k = random.choice([3, 5, 6, 8])
    d_mid = random.choice([2, 3, 4, 5, 6, 7])
    # -m/20 = -(k*100 + d_mid*10 + 5)/100 -> wait m = (k*100 + d_mid*10 + 5)/5 = k*20 + 2*d_mid + 1!
    m = k * 20 + 2 * d_mid + 1
    s_frac_dec = _fmt_dec_int_p10(-m * 5, 2) # -k, d_mid 5
    mode = random.choice(['max', 'min'])
    if mode == 'max':
        # -k,a7 > -k, d_mid 5 <=> k,a7 < k, d_mid 5 -> a < d_mid (since 7 > 5!) -> max a = d_mid - 1
        a_ans = d_mid - 1
        ask = 'lớn nhất'
        rel = '>'
        inv_rel = '<'
        ex_line = 'với $a = %s$ thì $%s,%s7 > %s$; còn với $a = %s$ thì $%s,%s7 < %s$' % (
            d_mid, k, d_mid, s_frac_dec[1:], a_ans, k, a_ans, s_frac_dec[1:]
        )
    else:
        # -k,a3 < -k, d_mid 5 <=> k,a3 > k, d_mid 5 -> a > d_mid (since 3 < 5!) -> min a = d_mid + 1
        a_ans = d_mid + 1
        ask = 'nhỏ nhất'
        rel = '<'
        inv_rel = '>'
        ex_line = 'với $a = %s$ thì $%s,%s3 < %s$; còn với $a = %s$ thì $%s,%s3 > %s$' % (
            d_mid, k, d_mid, s_frac_dec[1:], a_ans, k, a_ans, s_frac_dec[1:]
        )
    last_d = 7 if mode == 'max' else 3
    kq_str = str(a_ans)

    noidungcauhoi = ('Tìm chữ số $a$ %s sao cho $-%s,a%s %s \\dfrac{-%s}{20}$.' % (ask, k, last_d, rel, m))
    loigiai = (
        'Đổi $\\dfrac{-%s}{20} = \\dfrac{-%s}{100} = %s$.\\\\'
        'Điều kiện bài toán trở thành $-%s,a%s %s %s$, hay $%s,a%s %s %s$.\\\\'
        'Ta thấy %s. Vậy chữ số $a$ %s là $%s$.'
    ) % (m, m * 5, s_frac_dec, k, last_d, rel, s_frac_dec, k, last_d, inv_rel, s_frac_dec[1:], ex_line, ask, a_ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
