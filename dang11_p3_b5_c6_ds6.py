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

def bt_dang11_p3_b5_c6_ds6(self):
    # Dạng 11: Cân thăng bằng toán học nhiều khối (2x + w1 = (m/n)x + w2, TikZ) -> thập phân
    dec_pool = [Fraction(i, 4) for i in range(5, 39) if i % 4 != 0]
    while True:
        x_val = random.choice(dec_pool)
        kq_str = _frac_to_p3_str(x_val)
        if kq_str is None or ',' not in kq_str:
            continue
        k_left = random.choice([2, 3])
        f_right = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
        coef = Fraction(k_left, 1) - f_right
        w1 = random.choice([1, 2, 3])
        w2 = x_val * coef + w1
        if w2.denominator in (1, 2, 4, 5) and w2 > w1 and float(w2) <= 25:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (3.3,0) -- (3.7,0) -- (3.5,0.4) -- cycle;\n'
        '\\draw[line width=1pt] (0.5,0.4) -- (6.5,0.4);\n'
        '\\draw[line width=1pt] (0.5,0.4) -- (0.5,1.0);\n'
        '\\draw[line width=1pt] (6.5,0.4) -- (6.5,1.0);\n'
        '\\draw[line width=1pt] (-0.8,1.0) rectangle (0.6,2.1);\n'
        '\\node at (-0.1,1.55) {$%s x$};\n'
        '\\draw[line width=1pt] (0.8,1.0) rectangle (2.1,2.1);\n'
        '\\node at (1.45,1.55) {$%s\\text{ kg}$};\n'
        '\\draw[line width=1pt] (4.8,1.0) rectangle (6.3,2.1);\n'
        '\\node at (5.55,1.55) {$%s x$};\n'
        '\\draw[line width=1pt] (6.5,1.0) rectangle (8.0,2.1);\n'
        '\\node at (7.25,1.55) {$%s\\text{ kg}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (k_left, w1, _fmt_frac(f_right), _fmt_frac(w2))

    noidungcauhoi = ('Quan sát chiếc cân đang thăng bằng dưới đây (mỗi khối giống nhau nặng $x\\text{ kg}$). Khối lượng $x$ bằng bao nhiêu kilôgam (viết dưới dạng số thập phân)?\n%s' % tikz)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    diff_w = w2 - w1
    loigiai = (
        'Vì cân ở vị trí thăng bằng nên khối lượng hai đĩa cân bằng nhau:\\\\'
        '$%s x + %s = %s x + %s$.\\\\'
        'Suy ra $\\left(%s - %s\\right) x = %s - %s \\Rightarrow %s x = %s$.\\\\'
        'Do đó $x = %s : %s = %s = %s$ ($\\text{kg}$).'
    ) % (
        k_left, w1, _fmt_frac(f_right), _fmt_frac(w2),
        k_left, _fmt_frac(f_right), _fmt_frac(w2), w1, _fmt_frac(coef), _fmt_frac(diff_w),
        _fmt_frac(diff_w), _fmt_frac(coef), _fmt_frac(x_val), kq_str
    )

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
