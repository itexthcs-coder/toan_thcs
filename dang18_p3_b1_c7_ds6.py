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

def bt_dang18_p3_b1_c7_ds6(self):
    # Dạng 18 (Thực tế): Độ sâu các vị trí lặn biển dưới mực nước biển (TikZ cố định tọa độ)
    # Four depths: -n1/5 (-2.8 .. -4.8), -n2/10, -dec3, +dec4 -> find depth closest to sea level among underwater positions (largest negative)!
    # Keep depths in [-9.8, -1.2] so 1 decimal place -> len <= 4!
    k1 = random.choice([14, 16, 17, 18, 19]) # /5 -> -2,8 .. -3,8 (closest to 0!)
    v1_10 = -k1 * 2
    v2_10 = -random.choice([46, 54, 62])
    v3_100 = -random.choice([715, 785, 845])
    v4_10 = random.choice([15, 25, 35]) # above sea level

    s1 = _fmt_dec_int_p10(v1_10, 1)
    s2 = _fmt_dec_int_p10(v2_10, 1)
    s3 = _fmt_dec_int_p10(v3_100, 2)
    s4 = _fmt_dec_int_p10(v4_10, 1)
    kq_str = s1 # '-3,6' -> len 4!

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.6);\n'
        '\\draw[line width=1pt, dashed] (0,2.2) -- (4.2,2.2);\n'
        '\\draw[line width=1pt] (-0.15,2.2) -- (0.15,2.2);\n'
        '\\node[left=4pt] at (-0.15,2.2) {$0\\text{ m}$};\n'
        '\\fill (1.6,3.0) circle (1.5pt) node[right=4pt] {Phao tiêu: $+%s\\text{ m}$};\n'
        '\\fill (1.6,1.6) circle (1.5pt) node[right=4pt] {Rặng san hô: $\\dfrac{-%s}{5}\\text{ m}$};\n'
        '\\fill (1.6,1.0) circle (1.5pt) node[right=4pt] {Thợ lặn: $%s\\text{ m}$};\n'
        '\\fill (1.6,0.4) circle (1.5pt) node[right=4pt] {Robot lặn: $%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (s4, k1, s2, s3)

    noidungcauhoi = ('Trên sơ đồ mặt cắt mực nước biển ($0\\text{ m}$) dưới đây, độ cao của các vị trí dưới nước được biểu diễn bằng số âm. Trong các vị trí nằm dưới mực nước biển, độ cao (tính bằng mét dưới dạng số thập phân) của vị trí gần mặt biển nhất là bao nhiêu?\n%s' % tikz)
    loigiai = (
        'Các vị trí nằm dưới mực nước biển là rặng san hô ($\\dfrac{-%s}{5} = %s\\text{ m}$), thợ lặn ($%s\\text{ m}$) và robot lặn ($%s\\text{ m}$).\\\\'
        'So sánh ba số thập phân âm: $%s < %s < %s < 0$.\\\\'
        'Do đó rặng san hô gần mặt biển nhất với độ cao $%s\\text{ m}$.'
    ) % (k1, s1, s2, s3, s3, s2, s1, s1)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
