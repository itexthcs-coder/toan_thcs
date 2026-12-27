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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)

def bt_dang12_p1_b2_c6_ds6(self):
    # Dạng 12: Tìm mẫu số chung nhỏ nhất của ba phân số hoặc mẫu viết dưới dạng thừa số nguyên tố
    mode = random.choice(['three', 'prime_pow'])
    if mode == 'three':
        triples = [(3, 4, 9), (4, 6, 9), (5, 6, 15), (4, 8, 12), (3, 6, 10), (4, 9, 12)]
        b1, b2, b3 = random.choice(triples)
        a1, a2, a3 = -2, 1, -1
        while math.gcd(abs(a1), b1) != 1:
            a1 = -1
        while math.gcd(abs(a3), b3) != 1:
            a3 = 1
        mc = math.lcm(b1, math.lcm(b2, b3))
        da = '$%s$' % mc
        cand = [
            '$%s$' % (mc * 2),
            '$%s$' % (b1 * b2 * b3),
            '$%s$' % (mc + 6),
            '$%s$' % (mc // 2 if mc % 2 == 0 else mc + 3),
            '$%s$' % (b1 + b2 + b3 + 1),
            '$%s$' % (max(b1, b2, b3))
        ]
        noidungcauhoi = ('Mẫu số chung nhỏ nhất (dương) của ba phân số $\\dfrac{%s}{%s}$, $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ là' % (a1, b1, a2, b2, a3, b3))
        loigiai = ('Mẫu số chung nhỏ nhất của ba phân số là $\\text{BCNN}(%s, %s, %s) = %s$.' % (b1, b2, b3, mc))
    else:
        # Mau dang 2^p * 3^q va 2^r * 3^s
        p1, q1 = random.choice([(2, 2), (3, 1), (2, 3)])
        p2, q2 = random.choice([(1, 3), (3, 2), (2, 1)])
        while (p1, q1) == (p2, q2):
            p2, q2 = (3, 2)
        p_max, q_max = max(p1, p2), max(q1, q2)
        p_min, q_min = min(p1, p2), min(q1, q2)

        def fmt_pow(e2, e3):
            s2 = '2' if e2 == 1 else '2^{%s}' % e2
            s3 = '3' if e3 == 1 else '3^{%s}' % e3
            return '%s \\cdot %s' % (s2, s3)

        m1_str = fmt_pow(p1, q1)
        m2_str = fmt_pow(p2, q2)
        mc_str = fmt_pow(p_max, q_max)
        da = '$%s$' % mc_str
        cand = [
            '$%s$' % fmt_pow(p_min, q_min),
            '$%s$' % fmt_pow(p1 + p2, q1 + q2),
            '$%s$' % fmt_pow(p_max, q_min) if q_max != q_min else '$%s$' % fmt_pow(p_min, q_max),
            '$%s$' % fmt_pow(p_max + 1, q_max)
        ]
        noidungcauhoi = ('Mẫu số chung nhỏ nhất (dương) của hai phân số $\\dfrac{5}{%s}$ và $\\dfrac{-7}{%s}$ là' % (m1_str, m2_str))
        loigiai = ('Mẫu chung nhỏ nhất là $\\text{BCNN}(%s, %s)$, bằng tích các thừa số nguyên tố chung $2$ và $3$ với số mũ lớn nhất của mỗi thừa số: $%s$.' % (m1_str, m2_str, mc_str))

    distractors = []
    for c in cand:
        if c != da and c not in distractors:
            distractors.append(c)
        if len(distractors) == 3:
            break

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
