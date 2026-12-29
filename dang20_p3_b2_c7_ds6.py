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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p3_ans_str(val):
    f = Fraction(val)
    if f.denominator == 1:
        if -999 <= f.numerator <= 9999:
            return str(f.numerator)
        return None
    s = _fmt_dec(f)
    if len(s) > 4:
        return None
    if f < Fraction(-99, 10) or f > Fraction(999, 100):
        return None
    return s

def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang20_p3_b2_c7_ds6(self):
    # Dạng 20 (Thực tế - Hình học): Diện tích mảnh đất hình chữ nhật bị khoét góc hình chữ nhật nhỏ (TikZ cố định tọa độ)
    while True:
        L = Fraction(random.choice([125, 145, 165]), 10)
        W = Fraction(random.choice([8, 10, 12]), 1)
        lc = Fraction(random.choice([25, 35, 45]), 10)
        wc = Fraction(random.choice([2, 4]), 1)
        area = L * W - lc * wc
        kq_str = _p3_ans_str(area)
        if kq_str is not None and area.denominator == 1:
            break
    sL, sW, slc, swc = _fmt_dec(L), _fmt_dec(W), _fmt_dec(lc), _fmt_dec(wc)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (6,0) -- (6,2.2) -- (4.2,2.2) -- (4.2,3.4) -- (0,3.4) -- cycle;\n'
        '\\draw[line width=1pt, dashed] (4.2,3.4) -- (6,3.4) -- (6,2.2);\n'
        '\\node[left=3pt] at (0,1.7) {$%s\\text{ m}$};\n'
        '\\node[below=3pt] at (3,0) {$%s\\text{ m}$};\n'
        '\\node[above=2pt] at (5.1,3.4) {$%s\\text{ m}$};\n'
        '\\node[right=2pt] at (6,2.8) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sW, sL, slc, swc)

    noidungcauhoi = ('Một mảnh đất hình chữ nhật kích thước $%s\\text{ m} \\times %s\\text{ m}$ được cắt bỏ một góc hình chữ nhật kích thước $%s\\text{ m} \\times %s\\text{ m}$ như hình vẽ. Tính diện tích phần đất còn lại (tính bằng $\\text{m}^2$):\n%s' % (
        sL, sW, slc, swc, tikz
    ))
    loigiai = (
        'Diện tích hình chữ nhật ban đầu là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Diện tích phần góc cắt bỏ là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Diện tích phần đất còn lại là $%s - %s = %s\\text{ (m}^2\\text{)}$.'
    ) % (sL, sW, _fmt_dec(L * W), slc, swc, _fmt_dec(lc * wc), _fmt_dec(L * W), _fmt_dec(lc * wc), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
