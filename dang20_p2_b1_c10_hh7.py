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

def bt_dang20_p2_b1_c10_hh7(self):
    combos = [
        (1.0, 20, 10, 5, 700),
        (1.2, 20, 10, 6, 760),
        (1.5, 25, 10, 6, 920),
        (1.8, 20, 15, 6, 1020),
        (2.0, 25, 10, 8, 1060)
    ]
    v_lit, c, a, b, s_tp = random.choice(combos)
    v_cm3 = int(round(v_lit * 1000))
    s_day = a * b
    s_xq = 2 * (a + b) * c
    v_s = fmt_num(v_lit)
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.4,0);\n'
        '\\coordinate (D) at (3.2,0.8);\n'
        '\\coordinate (A) at (0.8,0.8);\n'
        '\\coordinate (B1) at (0,3.2);\n'
        '\\coordinate (C1) at (2.4,3.2);\n'
        '\\coordinate (D1) at (3.2,4.0);\n'
        '\\coordinate (A1) at (0.8,4.0);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\node[below] at (1.2,0) {$%s\\text{ cm}$};\n'
        '\\node[right] at (3.2,2.4) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(c))
    noidungcauhoi = ('Một hộp sữa tươi dạng hình hộp chữ nhật có dung tích $%s$ lít, chiều cao $%s\\text{ cm}$ và chiều dài mặt đáy $%s\\text{ cm}$ (coi phần mép gấp vỏ hộp không đáng kể, như hình vẽ).\n%s' % (v_s, str(c), str(a), tikz_code))
    list_1 = ['\\True Thể tích của hộp sữa bằng $%s\\text{ cm}^3$' % str(v_cm3), 'Thể tích của hộp sữa bằng $%s\\text{ cm}^3$' % str(v_cm3 // 10)]
    lg_1 = 'Đổi $%s$ lít $= %s\\text{ dm}^3 = %s\\text{ cm}^3$.' % (v_s, v_s, str(v_cm3))

    list_2 = ['\\True Diện tích mặt đáy của hộp sữa bằng $%s\\text{ cm}^2$' % str(s_day), 'Diện tích mặt đáy của hộp sữa bằng $%s\\text{ cm}^2$' % str(2 * s_day)]
    lg_2 = 'Diện tích mặt đáy của hộp sữa là $\\dfrac{%s}{%s} = %s\\text{ cm}^2$.' % (str(v_cm3), str(c), str(s_day))

    list_3 = ['\\True Chiều rộng mặt đáy của hộp sữa bằng $%s\\text{ cm}$' % str(b), 'Chiều rộng mặt đáy của hộp sữa bằng $%s\\text{ cm}$' % str(b + 3)]
    lg_3 = 'Chiều rộng đáy hộp sữa là $b = \\dfrac{%s}{%s} = %s\\text{ cm}$.' % (str(s_day), str(a), str(b))

    list_4 = ['\\True Diện tích vật liệu làm cả $6$ mặt vỏ hộp bằng $%s\\text{ cm}^2$' % str(s_tp), 'Diện tích vật liệu làm cả $6$ mặt vỏ hộp bằng $%s\\text{ cm}^2$' % str(s_xq)]
    lg_4 = 'Diện tích xung quanh là $2(%s + %s) \\cdot %s = %s\\text{ cm}^2$, cộng hai mặt đáy $2 \\cdot %s = %s\\text{ cm}^2$ cho tổng diện tích $%s\\text{ cm}^2$.' % (str(a), str(b), str(c), str(s_xq), str(s_day), str(2 * s_day), str(s_tp))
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
