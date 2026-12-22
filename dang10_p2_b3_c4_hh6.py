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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang10_p2_b3_c4_hh6(self):
    # (oa, bf_tenths) với bf ≈ oa * sqrt(3) chính xác tới 0,1
    data = [
        (3, 52),
        (4, 69),
        (5, 87),
        (6, 104),
        (8, 139),
        (10, 173),
    ]
    oa, bf10 = random.choice(data)
    bf_frac = Fraction(bf10, 10)
    bf_str = fmt_dec(bf_frac)
    cv_luc = 6 * oa
    s_thoi = Fraction(oa) * bf_frac / 2
    s_tg = s_thoi / 2
    s_luc = 3 * s_thoi

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.4); \\coordinate (B) at (120:1.4);\n'
        '\\coordinate (C) at (60:1.4); \\coordinate (D) at (0:1.4);\n'
        '\\coordinate (E) at (-60:1.4); \\coordinate (F) at (-120:1.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F) (B)--(F);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ tâm $O$ (như hình vẽ), biết $OA = %s\\text{ cm}$ và $BF = %s\\text{ cm}$. '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (oa, bf_str, tikz)
    )

    p1 = [
        ('\\True Chu vi của hình lục giác đều $ABCDEF$ bằng $%s\\text{ cm}$' % cv_luc,
         'Đúng. Lục giác đều $ABCDEF$ được ghép từ $6$ tam giác đều bằng nhau nên mỗi cạnh bằng $OA = %s\\text{ cm}$. Chu vi bằng $6 \\cdot %s = %s\\text{ (cm)}$.' % (oa, oa, cv_luc)),
        ('Chu vi của hình lục giác đều $ABCDEF$ bằng $%s\\text{ cm}$' % (3 * oa),
         'Sai. Lục giác đều có $6$ cạnh bằng $%s\\text{ cm}$ nên chu vi là $6 \\cdot %s = %s\\text{ (cm)}$.' % (oa, oa, cv_luc)),
    ]
    p2 = [
        ('\\True Diện tích của hình thoi $ABOF$ bằng $%s\\text{ cm}^2$' % fmt_dec(s_thoi),
         'Đúng. Hình thoi $ABOF$ có hai đường chéo là $OA = %s\\text{ cm}$ và $BF = %s\\text{ cm}$, nên $S_{ABOF} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (oa, bf_str, oa, bf_str, fmt_dec(s_thoi))),
        ('Diện tích của hình thoi $ABOF$ bằng $%s\\text{ cm}^2$' % fmt_dec(2 * s_thoi),
         'Sai. Diện tích hình thoi là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (oa, bf_str, fmt_dec(s_thoi))),
    ]
    p3 = [
        ('\\True Diện tích tam giác đều $OAB$ bằng $%s\\text{ cm}^2$' % fmt_dec(s_tg),
         'Đúng. Hình thoi $ABOF$ gồm $2$ tam giác đều $OAB$ và $OAF$ bằng nhau, nên $S_{OAB} = %s : 2 = %s\\text{ (cm}^2\\text{)}$.' % (fmt_dec(s_thoi), fmt_dec(s_tg))),
        ('Diện tích tam giác đều $OAB$ bằng $%s\\text{ cm}^2$' % fmt_dec(s_thoi),
         'Sai. Diện tích tam giác đều $OAB$ bằng một nửa diện tích hình thoi $ABOF$, tức là $%s\\text{ cm}^2$.' % fmt_dec(s_tg)),
    ]
    p4 = [
        ('\\True Diện tích của hình lục giác đều $ABCDEF$ bằng $%s\\text{ cm}^2$' % fmt_dec(s_luc),
         'Đúng. Lục giác đều gồm $6$ tam giác đều bằng nhau (bằng $3$ hình thoi $ABOF$) nên $S_{ABCDEF} = 3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (fmt_dec(s_thoi), fmt_dec(s_luc))),
        ('Diện tích của hình lục giác đều $ABCDEF$ bằng $%s\\text{ cm}^2$' % fmt_dec(6 * s_thoi),
         'Sai. Lục giác đều bằng $3$ lần diện tích hình thoi $ABOF$ (chứa $6$ tam giác đều), tức là $3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (fmt_dec(s_thoi), fmt_dec(s_luc))),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
