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

def bt_dang20_p3_b4_c7_ds6(self):
    # Dạng 20 (Thực tế + TikZ): Tính diện tích mỗi ô trồng cây còn lại sau khi trừ p% diện tích làm lối đi
    while True:
        a = Decimal('%d.%d' % (randint(8, 12), random.choice([2, 4, 5, 6, 8])))
        b = Decimal('%d.%d' % (randint(5, 7), random.choice([2, 4, 5, 6, 8])))
        p_path = random.choice([15, 20, 25])
        k = random.choice([6, 7, 9])
        total_area = a * b
        rem_area = total_area * Decimal(100 - p_path) / Decimal(100)
        cell_area = rem_area / Decimal(k)
        if Decimal('2.00') <= cell_area <= Decimal('9.50'):
            r2 = _round_dec(cell_area, '0.01')
            kq_str = _p3_ans_dec(r2, 2)
            if kq_str is not None:
                break

    sa, sb = _fmt_dec(a), _fmt_dec(b)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6.6,2.8);\n'
        '\\draw[line width=1pt, dashed] (0,0.7) -- (6.6,0.7);\n'
        '\\node[below=3pt] at (3.3,0) {$%s\\text{ m}$};\n'
        '\\node[left=3pt] at (0,1.4) {$%s\\text{ m}$};\n'
        '\\node at (3.3,0.35) {Lối đi ($%d\\%%$)};\n'
        '\\node[align=center] at (3.3,1.75) {Phần đất trồng cây\\\\chia đều thành $%d$ ô};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sa, sb, p_path, k)

    noidungcauhoi = ('Một mảnh đất hình chữ nhật dài $%s\\text{ m}$, rộng $%s\\text{ m}$. Người ta dành $%d\\%%$ diện tích mảnh đất để làm lối đi, phần diện tích còn lại được chia đều thành $%d$ ô để trồng cây (như hình vẽ). Diện tích mỗi ô trồng cây bằng bao nhiêu mét vuông (làm tròn kết quả đến hàng phần trăm)?\n%s' % (sa, sb, p_path, k, tikz))
    loigiai = (
        'Diện tích cả mảnh đất là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Phần diện tích còn lại chiếm $100\\%% - %d\\%% = %d\\%%$, tương ứng bằng $%s \\cdot \\dfrac{%d}{100} = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Diện tích mỗi ô trồng cây là $%s : %d = %s\\ldots\\text{ (m}^2\\text{)}$.\\\\'
        'Làm tròn kết quả đến hàng phần trăm ta được $%s\\text{ m}^2$.'
    ) % (sa, sb, _fmt_dec(total_area), p_path, 100 - p_path, _fmt_dec(total_area), 100 - p_path, _fmt_dec(rem_area),
         _fmt_dec(rem_area), k, _fmt_dec_fixed(cell_area, 4), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
