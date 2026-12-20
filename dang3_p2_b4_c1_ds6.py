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

def bt_dang3_p2_b4_c1_ds6(self):
    step = random.choice([2, 3, 5, 10])
    # Fixed ticks 0..9: top arrow 0->3 (3*step), then 3->8 (5*step), bottom 0->8 (8*step)
    p1 = 3 * step
    p2 = 5 * step
    p3 = 8 * step
    labels_tikz = " ".join(["\\draw[line width=1pt] (%d,-0.12)--(%d,0.12) node[below=4pt] {$%d$};" % (i, i, i * step) for i in range(10)])

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0)--(9.6,0);
%s
\\node[above=2pt] at (0,0.05) {$O$};
\\draw[->, dashed, line width=1pt] (0,0.55)--(3,0.55);
\\node[above] at (1.5,0.55) {$%s$};
\\draw[->, dashed, line width=1pt] (3,0.55)--(8,0.55);
\\node[above] at (5.5,0.55) {$%s$};
\\draw[->, line width=1pt] (0,-0.85)--(8,-0.85);
\\node[below] at (4,-0.85) {$%s$};
\\draw[dotted, line width=0.8pt] (3,0)--(3,0.55) (8,-0.85)--(8,0.55);
\\end{tikzpicture}
\\end{center}""" % (labels_tikz, str(p1), str(p2), str(p3))

    noidungcauhoi = "Quan sát hình vẽ minh họa trên tia số gốc $O$ dưới đây: %s Xét tính đúng, sai của các khẳng định sau:" % tikz

    list_nb_da_1 = [
        "\\True Hình vẽ minh họa cho phép cộng $%s + %s = %s$" % (p1, p2, p3),
        "Hình vẽ minh họa cho phép cộng $%s + %s = %s$" % (p1, p3, p1 + p3),
    ]
    loigiai_nb_1 = "Từ điểm $0$ tiến sang phải $%s$ đơn vị đến $%s$, rồi tiến thêm $%s$ đơn vị đến $%s$, minh họa phép cộng $%s + %s = %s$." % (p1, p1, p2, p3, p1, p2, p3)

    list_th_da_1 = [
        "\\True Nếu từ điểm $%s$ lùi sang trái $%s$ đơn vị thì ta trở về đúng điểm $%s$, minh họa cho phép trừ $%s - %s = %s$" % (p3, p2, p1, p3, p2, p1),
        "Nếu từ điểm $%s$ lùi sang trái $%s$ đơn vị thì ta dừng lại ở điểm $%s$" % (p3, p2, p2),
    ]
    loigiai_th_1 = "Từ điểm $%s$ lùi sang trái $%s$ đơn vị ta được $%s - %s = %s$, tức là về đúng điểm $%s$." % (p3, p2, p3, p2, p1, p1)

    too_far = p3 + step
    list_vd_da_1 = [
        "\\True Từ điểm $%s$, nếu lùi sang trái $%s$ đơn vị thì vượt quá gốc $O$ về bên trái nên phép trừ $%s - %s$ không thực hiện được trong $\\mathbb{N}$" % (p3, too_far, p3, too_far),
        "Phép trừ $%s - %s$ thực hiện được trên tia số các số tự nhiên và cho kết quả nằm bên phải gốc $O$" % (p3, too_far),
    ]
    loigiai_vd_1 = "Vì $%s < %s$ nên điểm đích vượt sang trái gốc $O$, phép trừ $%s - %s$ không thực hiện được trong $\\mathbb{N}$." % (p3, too_far, p3, too_far)

    list_vdc_da_1 = [
        "\\True Điểm nằm chính giữa hai điểm $%s$ và $%s$ trên tia số biểu diễn số $%s$" % (p1, p3, (p1 + p3) // 2) if (p1 + p3) % 2 == 0 else "\\True Khoảng cách từ điểm $%s$ đến điểm $%s$ bằng $%s$ lần độ dài một khoảng chia liên tiếp" % (p1, p3, 5),
        "Điểm biểu diễn số $%s$ nằm ngay bên trái điểm $%s$ trên tia số" % (p3, p1),
    ]
    if (p1 + p3) % 2 == 0:
        loigiai_vdc_1 = "Số chính giữa $%s$ và $%s$ là $(%s + %s) : 2 = %s$ (cách đều hai điểm $%s$ đơn vị)." % (p1, p3, p1, p3, (p1 + p3) // 2, (p3 - p1) // 2)
    else:
        loigiai_vdc_1 = "Từ điểm $%s$ (vạch thứ $3$) đến điểm $%s$ (vạch thứ $8$) có $8 - 3 = 5$ khoảng chia liên tiếp (mỗi khoảng ứng với $%s$ đơn vị)." % (p1, p3, step)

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
