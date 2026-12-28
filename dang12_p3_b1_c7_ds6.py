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

def bt_dang12_p3_b1_c7_ds6(self):
    # Dạng 12: Xác định số thập phân biểu diễn điểm M trên trục số biết vị trí điểm đối xứng A (TikZ cố định tọa độ)
    # Fixed axis: 0 at x=4, ticks every 0.5 cm.
    # Let's place A at x=1 (tick -6 from 0) and M at x=6 (tick +4 from 0) or vice versa!
    # Step u per 2 ticks -> let each tick be 0,25 or 0,5!
    # Wait: if A is given as a fraction -m/n, e.g. A = -9/4 (-2,25) or -3/2 (-1,5) or -9/5 (-1,8):
    # Here A is at 3 unit-intervals left of 0 (x=1, labels at x=1, 2, 3, 4, 5, 6, 7)!
    # Let 0 be at x=4. Every 1.0 cm = 1 step. Tick marks at x=0, 1, 2, 3, 4, 5, 6, 7, 8!
    #Wait: A is at x=1 (-3 steps from 0), M is at x=6 (+2 steps from 0) -> Wait if A is at x=1, then 1 step = |A|/3.
    # Pick |A| divisible by 3: A = -3/4 (-0,75 -> 1 step = 0,25 -> M at +2 steps = 0,5),
    # or A = -9/4 (-2,25 -> 1 step = 0,75 -> M at +2 steps = 1,5),
    # or A = -9/5 (-1,8 -> 1 step = 0,6 -> M at +2 steps = 1,2),
    # or A = -6/5 (-1,2 -> 1 step = 0,4 -> M at +2 steps = 0,8),
    # or A = -3/5 (-0,6 -> 1 step = 0,2 -> M at +2 steps = 0,4)!
    # Even better: ask for B at x=2 (-2 steps) or M at x=6 (+2 steps) or N at x=5 (+1 step)!
    cases = [
        (-3, 5, -60, 20),   # A=-3/5=-0,6 -> step=0,2 -> N(+1)=0,2; M(+2)=0,4; P(-1)=-0,2
        (-6, 5, -120, 40),  # A=-6/5=-1,2 -> step=0,4 -> M(+2)=0,8
        (-9, 5, -180, 60),  # A=-9/5=-1,8 -> step=0,6 -> M(+2)=1,2
        (-3, 4, -75, 25),   # A=-3/4=-0,75 -> step=0,25 -> M(+2)=0,5
        (-9, 4, -225, 75),  # A=-9/4=-2,25 -> step=0,75 -> M(+2)=1,5
    ]
    numA, denA, vA100, step100 = random.choice(cases)
    sA = _fmt_dec_int_p10(vA100, 2)
    s_step = _fmt_dec_int_p10(step100, 2)
    pos_idx = 2
    vM100 = pos_idx * step100
    sM = _fmt_dec_int_p10(vM100, 2)

    ticks = '\n'.join(
        '\\draw[line width=1pt] (%s,-0.12) -- (%s,0.12);' % (i, i)
        for i in range(9)
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-0.4,0) -- (8.6,0);\n'
        '%s\n'
        '\\node[below=8pt] at (4,-0.12) {$0$};\n'
        '\\fill (1,0) circle (1.5pt) node[above=5pt] {$A$};\n'
        '\\fill (6,0) circle (1.5pt) node[above=5pt] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (ticks)

    kq_str = sM
    dir_txt = 'bên trái' if pos_idx < 0 else 'bên phải'

    noidungcauhoi = ('Trên trục số dưới đây (các khoảng chia nhỏ đều bằng nhau), điểm $A$ biểu diễn phân số $\\dfrac{%s}{%s}$. Điểm $M$ biểu diễn số thập phân nào?\n%s' % (
        numA, denA, tikz
    ))
    loigiai = (
        'Đổi $\\dfrac{%s}{%s} = %s$. Vì điểm $A$ nằm bên trái gốc $0$ đúng $3$ khoảng chia nhỏ nên mỗi khoảng chia ứng với $%s$ đơn vị.\\\\'
        'Điểm $M$ nằm %s gốc $0$ đúng $%s$ khoảng chia nhỏ nên điểm $M$ biểu diễn số thập phân $%s$.'
    ) % (numA, denA, sA, s_step, dir_txt, abs(pos_idx), sM)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
