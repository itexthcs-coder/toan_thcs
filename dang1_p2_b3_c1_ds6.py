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
from PyQt5.QtCore import Qt

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang1_p2_b3_c1_ds6(self):
    a = random.choice([1, 2, 3])
    b = random.choice(list(range(a + 2, 7)))
    c = random.choice(list(range(b + 2, 10)))
    d = c + 1
    succ_a = a + 1
    dist_ac = c - a
    wrong_dist = dist_ac - 1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0)--(10.6,0);\n'
        '\\foreach \\i in {0,...,10} {\n'
        '  \\draw[line width=1pt] (\\i,0.1)--(\\i,-0.1);\n'
        '  \\node[below] at (\\i,-0.15) {$\\i$};\n'
        '}\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (%s,0);\n'
        '\\coordinate (B) at (%s,0);\n'
        '\\coordinate (C) at (%s,0);\n'
        '\\coordinate (D) at (%s,0);\n'
        '\\fill (O) circle (1.5pt) node[above] {$O$};\n'
        '\\fill (A) circle (1.8pt) node[above] {$A$};\n'
        '\\fill (B) circle (1.8pt) node[above] {$B$};\n'
        '\\fill (C) circle (1.8pt) node[above] {$C$};\n'
        '\\fill (D) circle (1.8pt) node[above] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, b, c, d)
    )

    noidungcauhoi = ('Quan sát bốn điểm $A, B, C, D$ được đánh dấu trên tia số gốc $O$ dưới đây:\n%s' % tikz)

    list_nb_da_1 = [
        '\\True Điểm $A$ biểu diễn số $%s$ và nằm bên trái điểm $B$ (số $%s$)' % (a, b),
        'Điểm $A$ nằm bên phải điểm $B$',
    ]
    loigiai_nb_1 = ('Trên tia số nằm ngang, điểm $A$ ở vạch $%s$ và điểm $B$ ở vạch $%s$; vì $%s < %s$ nên $A$ nằm bên trái $B$.' % (a, b, a, b))

    list_th_da_1 = [
        '\\True Điểm $B$ nằm giữa hai điểm $A$ và $C$ vì $%s < %s < %s$' % (a, b, c),
        'Điểm $C$ nằm giữa hai điểm $A$ và $B$',
    ]
    loigiai_th_1 = ('Vì $%s < %s < %s$ nên điểm $B$ ($%s$) nằm bên phải $A$ ($%s$) và bên trái $C$ ($%s$), tức nằm giữa $A$ và $C$.' % (a, b, c, b, a, c))

    list_vd_da_1 = [
        '\\True Hai số biểu diễn bởi hai điểm $C$ và $D$ là hai số tự nhiên liên tiếp',
        'Hai số biểu diễn bởi hai điểm $A$ và $B$ là hai số tự nhiên liên tiếp',
    ]
    loigiai_vd_1 = ('Điểm $C$ biểu diễn số $%s$ và điểm $D$ biểu diễn số $%s$; đây là hai số tự nhiên liên tiếp ($%s$ là số liền sau của $%s$).' % (c, d, d, c))

    list_vdc_da_1 = [
        '\\True Điểm biểu diễn số tự nhiên liền sau của số $%s$ nằm giữa điểm $A$ và điểm $B$' % a,
        'Khoảng cách giữa điểm $A$ và điểm $C$ trên tia số là $%s$ đơn vị' % wrong_dist,
    ]
    loigiai_vdc_1 = ('Số liền sau của $%s$ là $%s$; vì $%s < %s < %s$ nên điểm $%s$ nằm giữa điểm $A$ ($%s$) và điểm $B$ ($%s$). Còn khoảng cách giữa $A$ và $C$ là $%s - %s = %s$ đơn vị.'
                     % (a, succ_a, a, succ_a, b, succ_a, a, b, c, a, dist_ac))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
