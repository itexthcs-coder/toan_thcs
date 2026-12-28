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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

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

def bt_dang17_p3_b4_c6_ds6(self):
    # Dạng 17 (Ứng dụng): Hai xe đi ngược chiều gặp nhau với vận tốc phân số/nguyên (TikZ)
    while True:
        t_meet = Fraction(random.choice([3, 5, 7, 9, 11, 13]), random.choice([2, 4, 5]))
        kq_str = _frac_to_p3_str(t_meet)
        if kq_str is None or ',' not in kq_str:
            continue
        v1 = Fraction(random.choice([25, 35, 45, 55]), random.choice([2, 3, 4]))
        v2 = Fraction(random.choice([35, 45, 55, 65]), random.choice([2, 3, 4]))
        if v1.denominator > 1 and v2.denominator > 1 and v1 != v2:
            S_ab = (v1 + v2) * t_meet
            if S_ab.denominator <= 20 and 20 <= float(S_ab) <= 300:
                break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (8,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below=3pt] {$A$};\n'
        '\\fill (8,0) circle (1.5pt) node[below=3pt] {$B$};\n'
        '\\draw[line width=1pt, ->] (0.3,0.4) -- (1.8,0.4) node[midway, above=2pt] {$%s\\text{ km/h}$};\n'
        '\\draw[line width=1pt, ->] (7.7,0.4) -- (6.2,0.4) node[midway, above=2pt] {$%s\\text{ km/h}$};\n'
        '\\node[below=3pt] at (4,0) {$AB = %s\\text{ km}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_frac(v1), _fmt_frac(v2), _fmt_frac(S_ab))

    noidungcauhoi = ('Hai xe xuất phát cùng một lúc và đi ngược chiều nhau từ hai địa điểm $A$ và $B$ cách nhau $%s\\text{ km}$ với vận tốc lần lượt là $%s\\text{ km/h}$ và $%s\\text{ km/h}$. Hỏi sau bao nhiêu giờ kể từ lúc xuất phát thì hai xe gặp nhau (viết kết quả dưới dạng số thập phân)?\n%s' % (
        _fmt_frac(S_ab), _fmt_frac(v1), _fmt_frac(v2), tikz
    ))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    v_sum = v1 + v2
    loigiai = (
        'Tổng vận tốc của hai xe là:\\\\'
        '$%s + %s = %s$ ($\\text{km/h}$).\\\\'
        'Thời gian để hai xe gặp nhau kể từ lúc xuất phát là:\\\\'
        '$%s : %s = %s = %s$ (giờ).\\\\'
        'Vậy hai xe gặp nhau sau $%s$ giờ.'
    ) % (
        _fmt_frac(v1), _fmt_frac(v2), _fmt_frac(v_sum),
        _fmt_frac(S_ab), _fmt_frac(v_sum), _fmt_frac(t_meet), kq_str, kq_str
    )

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
