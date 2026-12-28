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

def bt_dang20_p3_b1_c7_ds6(self):
    # Dạng 20 (Thực tế): Thước đo mực nước hồ thủy điện qua 4 tháng (TikZ cố định tọa độ) -> tìm mực nước thấp thứ hai (len<=4)
    # Four months: -k1/5 (-2,6..-3,8), -k2/10 (-4,1..-4,9), -dec3 (-5,25..-6,45), +dec4 (+1,25..+2,45)
    k1 = random.choice([13, 14, 16, 17]) # /5 -> -2,6 .. -3,4 (second lowest!)
    v1_10 = -k1 * 2
    v2_10 = -random.choice([42, 46, 51, 56]) # (lowest!) -> -4,2 .. -5,6
    v3_10 = -random.choice([15, 18, 22])     # highest negative -> -1,5 .. -2,2
    v4_100 = random.choice([135, 165, 185])  # positive -> +1,35 .. +1,85

    s1 = _fmt_dec_int_p10(v1_10, 1)
    s2 = _fmt_dec_int_p10(v2_10, 1)
    s3 = _fmt_dec_int_p10(v3_10, 1)
    s4 = _fmt_dec_int_p10(v4_100, 2)
    kq_str = s1 # '-3,4' -> len 4!

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.6);\n'
        '\\draw[line width=1pt, dashed] (0,2.3) -- (4.4,2.3);\n'
        '\\draw[line width=1pt] (-0.15,2.3) -- (0.15,2.3);\n'
        '\\node[left=4pt] at (-0.15,2.3) {$0\\text{ m}$};\n'
        '\\fill (1.6,3.0) circle (1.5pt) node[right=4pt] {Tháng 1: $+%s\\text{ m}$};\n'
        '\\fill (1.6,1.7) circle (1.5pt) node[right=4pt] {Tháng 2: $%s\\text{ m}$};\n'
        '\\fill (1.6,1.1) circle (1.5pt) node[right=4pt] {Tháng 3: $\\dfrac{-%s}{5}\\text{ m}$};\n'
        '\\fill (1.6,0.5) circle (1.5pt) node[right=4pt] {Tháng 4: $%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (s4, s3, k1, s2)

    noidungcauhoi = ('Quan sát thước đo mực nước hồ thủy điện so với mực chuẩn $0\\text{ m}$ trong 4 tháng dưới đây. Hãy cho biết mực nước thấp thứ hai trong 4 tháng đó là bao nhiêu mét (viết dưới dạng số thập phân)?\n%s' % tikz)
    loigiai = (
        'Đổi mực nước tháng 3: $\\dfrac{-%s}{5} = \\dfrac{%s}{10} = %s\\text{ m}$.\\\\'
        'Sắp xếp mực nước 4 tháng từ thấp đến cao: $%s < %s < %s < %s$.\\\\'
        'Vậy mực nước thấp thứ hai là $%s\\text{ m}$.'
    ) % (k1, v1_10, s1, s2, s1, s3, s4, s1)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
