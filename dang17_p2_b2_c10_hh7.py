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


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang17_p2_b2_c10_hh7(self):
    combos = [
        (30, 15, 15, 60, 20),
        (40, 20, 20, 50, 30),
        (36, 24, 20, 50, 25),
        (28, 12, 10, 60, 20)
    ]
    a, b, c, h, gia = random.choice(combos)
    C = a + b + 2 * c
    s_cm2 = C * h
    s_m2 = s_cm2 / 10000.0
    tien = s_m2 * gia
    sm2_s = fmt_num(s_m2)
    tien_s = fmt_num(tien)
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.72, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (2.8,0);\n'
        '\\coordinate (C) at (2.1,1.1);\n'
        '\\coordinate (D) at (0.7,1.1);\n'
        '\\coordinate (A1) at (3.6,1.3);\n'
        '\\coordinate (B1) at (6.4,1.3);\n'
        '\\coordinate (C1) at (5.7,2.4);\n'
        '\\coordinate (D1) at (4.3,2.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (B)--(B1)--(C1)--(C) (D)--(D1)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(D1);\n'
        '\\node[below] at (1.4,0) {$%s\\text{ cm}$};\n'
        '\\node[above] at (1.4,1.1) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0.35,0.55) {$%s\\text{ cm}$};\n'
        '\\node[below right] at (4.6,0.65) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(b), str(c), str(h))
    noidungcauhoi = ('Một khúc gỗ chặn bánh xe có dạng hình lăng trụ đứng dài $%s\\text{ cm}$, đáy là hình thang cân có đáy lớn $%s\\text{ cm}$, đáy nhỏ $%s\\text{ cm}$ và hai cạnh bên đều bằng $%s\\text{ cm}$ (như hình vẽ). Người ta sơn bốn mặt xung quanh khúc gỗ (không sơn hai đầu hình thang cân) với chi phí $%s$ nghìn đồng$/\\text{m}^2$.\n%s' % (str(h), str(a), str(b), str(c), str(gia), tikz_code))
    list_1 = ['\\True Chu vi một đáy hình thang cân bằng $%s\\text{ cm}$' % str(C), 'Chu vi một đáy hình thang cân bằng $%s\\text{ cm}$' % str(a + b + c)]
    lg_1 = 'Chu vi một đáy hình thang cân là $%s + %s + 2 \\cdot %s = %s\\text{ cm}$.' % (str(a), str(b), str(c), str(C))

    list_2 = ['\\True Diện tích xung quanh cần sơn bằng $%s\\text{ cm}^2$' % str(s_cm2), 'Diện tích xung quanh cần sơn bằng $%s\\text{ cm}^2$' % str((a + b) * h)]
    lg_2 = 'Diện tích xung quanh khúc gỗ là $%s \\cdot %s = %s\\text{ cm}^2$.' % (str(C), str(h), str(s_cm2))

    list_3 = ['\\True Khi đổi ra đơn vị mét vuông, diện tích cần sơn bằng $%s\\text{ m}^2$' % sm2_s, 'Khi đổi ra đơn vị mét vuông, diện tích cần sơn bằng $%s\\text{ m}^2$' % fmt_num(s_cm2 / 100.0)]
    lg_3 = 'Đổi $%s\\text{ cm}^2 = \\dfrac{%s}{10\\,000} = %s\\text{ m}^2$.' % (str(s_cm2), str(s_cm2), sm2_s)

    list_4 = ['\\True Tổng chi phí sơn xung quanh khúc gỗ bằng $%s$ nghìn đồng' % tien_s, 'Tổng chi phí sơn xung quanh khúc gỗ bằng $%s$ nghìn đồng' % fmt_num(tien * 10)]
    lg_4 = 'Chi phí sơn là $%s \\cdot %s = %s$ (nghìn đồng).' % (sm2_s, str(gia), tien_s)
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        a1 = random.choice(list_1)
        a2 = random.choice(list_2)
        a3 = random.choice(list_3)
        a4 = random.choice(list_4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg_1, lg_2, lg_3, lg_4]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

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
