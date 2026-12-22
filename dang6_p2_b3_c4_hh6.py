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

def bt_dang6_p2_b3_c4_hh6(self):
    # (d1, d2, canh c, s, h = s/c)
    triples = [
        (6, 8, 5),
        (12, 16, 10),
        (24, 32, 20),
        (30, 40, 25),
    ]
    d1, d2, c = random.choice(triples)
    cv = 4 * c
    dt = (d1 * d2) // 2
    h_frac = Fraction(dt, c)
    h_str = fmt_dec(h_frac)
    h_sai = fmt_dec(h_frac + 1)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.0,0); \\coordinate (C) at (2.0,0);\n'
        '\\coordinate (B) at (0,1.2); \\coordinate (D) at (0,-1.2); \\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$}; \\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thoi $ABCD$ có cạnh $AB = %s\\text{ cm}$, hai đường chéo $BD = %s\\text{ cm}$ và $AC = %s\\text{ cm}$ cắt nhau tại $O$ (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (c, d1, d2, tikz)
    )

    p1 = [
        ('\\True Độ dài đoạn $OB$ bằng $%s\\text{ cm}$ và đoạn $OC$ bằng $%s\\text{ cm}$' % (d1 // 2, d2 // 2),
         'Đúng. Hai đường chéo hình thoi cắt nhau tại trung điểm mỗi đường nên $OB = %s : 2 = %s\\text{ (cm)}$ và $OC = %s : 2 = %s\\text{ (cm)}$.' % (d1, d1 // 2, d2, d2 // 2)),
        ('Độ dài đoạn $OB$ bằng $%s\\text{ cm}$ và đoạn $OC$ bằng $%s\\text{ cm}$' % (d1 // 2, d2),
         'Sai. $O$ là trung điểm của cả hai đường chéo nên $OB = %s\\text{ cm}$ và $OC = %s\\text{ cm}$.' % (d1 // 2, d2 // 2)),
    ]
    p2 = [
        ('\\True Chu vi của hình thoi $ABCD$ bằng $%s\\text{ cm}$' % cv,
         'Đúng. Chu vi hình thoi là $4 \\cdot %s = %s\\text{ (cm)}$.' % (c, cv)),
        ('Chu vi của hình thoi $ABCD$ bằng $%s\\text{ cm}$' % (d1 + d2),
         'Sai. Chu vi hình thoi bằng $4$ lần độ dài cạnh: $4 \\cdot %s = %s\\text{ (cm)}$.' % (c, cv)),
    ]
    p3 = [
        ('\\True Diện tích của hình thoi $ABCD$ bằng $%s\\text{ cm}^2$' % dt,
         'Đúng. Diện tích hình thoi là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d1, d2, dt)),
        ('Diện tích của hình thoi $ABCD$ bằng $%s\\text{ cm}^2$' % (d1 * d2),
         'Sai. Diện tích hình thoi bằng nửa tích hai đường chéo: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d1, d2, dt)),
    ]
    p4 = [
        ('\\True Chiều cao của hình thoi (khi coi hình thoi là hình bình hành) bằng $%s\\text{ cm}$' % h_str,
         'Đúng. Ta có $S = AB \\cdot h$, suy ra chiều cao $h = %s : %s = %s\\text{ (cm)}$.' % (dt, c, h_str)),
        ('Chiều cao của hình thoi (khi coi hình thoi là hình bình hành) bằng $%s\\text{ cm}$' % h_sai,
         'Sai. Áp dụng công thức $S = a \\cdot h$, chiều cao bằng $%s : %s = %s\\text{ (cm)}$.' % (dt, c, h_str)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
