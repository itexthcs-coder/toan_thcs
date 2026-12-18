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

def bt_dang17_p2_b1_c10_hh7(self):
    a = random.choice([2.0, 2.5])
    b = random.choice([1.2, 1.5, 1.6])
    h1 = random.choice([0.5, 0.8])
    # Đảm bảo n1 nguyên: 1000*a*b*h1 chia hết cho 20 => 50*a*b*h1 nguyên
    # Chọn các bộ chuẩn đẹp:
    combos = [
        (2.0, 1.5, 0.8, 120, 60, 1.2),
        (2.0, 1.2, 0.5, 60, 60, 1.0),
        (2.5, 1.6, 0.5, 100, 100, 1.0),
        (2.5, 1.2, 0.8, 120, 60, 1.2)
    ]
    a, b, h1, n1, n2, H = random.choice(combos)
    v1_lit = 20 * n1
    v1_m3 = v1_lit / 1000.0
    a_s = fmt_num(a)
    b_s = fmt_num(b)
    h1_s = fmt_num(h1)
    H_s = fmt_num(H)
    v1_m3_s = fmt_num(v1_m3)
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (5.4,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.6);\n'
        '\\coordinate (C1) at (4.4,2.6);\n'
        '\\coordinate (D1) at (5.4,3.6);\n'
        '\\coordinate (A1) at (1.0,3.6);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.6)--(4.4,1.6)--(5.4,2.6);\n'
        '\\node[below] at (2.2,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,0.8) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a_s, h1_s)
    noidungcauhoi = ('Một bể nước dạng hình hộp chữ nhật có chiều dài $%s\\text{ m}$. Ban đầu bể không có nước; sau khi đổ vào bể $%s$ thùng nước (mỗi thùng chứa $20$ lít) thì mực nước dâng cao $%s\\text{ m}$ (như hình vẽ). Đổ thêm $%s$ thùng nước cùng loại nữa thì nước vừa đầy bể.\n%s' % (a_s, str(n1), h1_s, str(n2), tikz_code))
    list_1 = ['\\True Lượng nước đổ vào lần đầu bằng $%s\\text{ m}^3$' % v1_m3_s, 'Lượng nước đổ vào lần đầu bằng $%s\\text{ m}^3$' % fmt_num(v1_lit / 100.0)]
    lg_1 = 'Thể tích nước lần đầu là $%s \\cdot 20 = %s$ lít $= %s\\text{ dm}^3 = %s\\text{ m}^3$.' % (str(n1), str(v1_lit), str(v1_lit), v1_m3_s)

    list_2 = ['\\True Chiều rộng của bể nước bằng $%s\\text{ m}$' % b_s, 'Chiều rộng của bể nước bằng $%s\\text{ m}$' % fmt_num(b + 0.5)]
    lg_2 = 'Chiều rộng của bể nước là $b = \\dfrac{%s}{%s \\cdot %s} = %s\\text{ m}$.' % (v1_m3_s, a_s, h1_s, b_s)

    list_3 = ['\\True Tổng cộng cần đổ $%s$ thùng nước thì đầy bể' % str(n1 + n2), 'Khi đầy bể, lượng nước chứa được ít hơn $%s$ lít' % str(v1_lit)]
    lg_3 = 'Tổng số thùng nước để đầy bể là $%s + %s = %s$ (thùng).' % (str(n1), str(n2), str(n1 + n2))

    list_4 = ['\\True Chiều cao của bể nước bằng $%s\\text{ m}$' % H_s, 'Chiều cao của bể nước bằng $%s\\text{ m}$' % fmt_num(H + 0.4)]
    lg_4 = 'Khi đổ tổng cộng $%s$ thùng nước thì thể tích nước là $%s \\cdot 20 = %s$ lít $= %s\\text{ m}^3$, suy ra chiều cao bể là $\\dfrac{%s}{%s \\cdot %s} = %s\\text{ m}$.' % (str(n1 + n2), str(n1 + n2), str(20 * (n1 + n2)), fmt_num(20 * (n1 + n2) / 1000.0), fmt_num(20 * (n1 + n2) / 1000.0), a_s, b_s, H_s)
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
