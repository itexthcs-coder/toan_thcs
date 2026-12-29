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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        s = ip + '.' + fp if fp else ip
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
        return ('-' if neg else '') + _fmt_int_sep(int(ip)) + ',' + fp
    return ('-' if neg else '') + _fmt_int_sep(int(body))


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

def bt_dang10_p3_b4_c7_ds6(self):
    # Dạng 10: Tính tỉ số phần trăm diện tích tam giác ABM so với hình chữ nhật ABCD (TikZ cố định tọa độ)
    while True:
        ab = random.choice([8, 10, 12, 15, 20])
        bc = random.choice([6, 8, 10, 12])
        am = randint(2, ab - 2)
        # S_ABCD = ab * bc, S_ABM = (ab_or_am * bc) / 2 -> wait: triangle ABM with M on AD? Or triangle MBC with M on AB!
        # Let M be on AD: AM = am, B is vertex -> S_ABM = 1/2 * AM * AB! Let's put M on AD: AM = am (< bc)
        if am < bc and ab > bc:
            S_rect = ab * bc
            # S_ABM = (am * ab) / 2 -> ratio = (am / (2 * bc)) * 100%
            if (am * 100) % (2 * bc) == 0:
                pct = (am * 100) // (2 * bc)
                kq_str = _p3_ans_dec(Decimal(pct), 0)
                if kq_str is not None and pct >= 5:
                    break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (4.8,2.4);\n'
        '\\coordinate (C) at (4.8,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (B)--(M);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[left] {$M$};\n'
        '\\node[above] at (2.4,2.4) {$%d\\text{ cm}$};\n'
        '\\node[right] at (4.8,1.2) {$%d\\text{ cm}$};\n'
        '\\node[left] at (0,1.7) {$%d\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (ab, bc, am)

    S_tri = Decimal(am * ab) / Decimal(2)
    noidungcauhoi = ('Cho hình chữ nhật $ABCD$ có $AB = %d\\text{ cm}$, $BC = %d\\text{ cm}$. Lấy điểm $M$ trên cạnh $AD$ sao cho $AM = %d\\text{ cm}$ (xem hình vẽ). Diện tích tam giác $ABM$ chiếm bao nhiêu phần trăm diện tích hình chữ nhật $ABCD$?\n%s' % (ab, bc, am, tikz))
    loigiai = (
        'Diện tích hình chữ nhật $ABCD$ là $S_{ABCD} = %d \\cdot %d = %d\\text{ (cm}^2\\text{)}$.\\\\'
        'Diện tích tam giác vuông $ABM$ là $S_{ABM} = \\dfrac{%d \\cdot %d}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Tỉ số phần trăm của diện tích tam giác $ABM$ so với hình chữ nhật $ABCD$ là $\\dfrac{%s}{%d} \\cdot 100\\%% = %s\\%%$.'
    ) % (ab, bc, S_rect, am, ab, _fmt_dec(S_tri), _fmt_dec(S_tri), S_rect, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
