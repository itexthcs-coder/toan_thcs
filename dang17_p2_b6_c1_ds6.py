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

def bt_dang17_p2_b6_c1_ds6(self):
    # M_earth = k * 10^20 (e.g. 60 * 10^20), consumption = m * 10^6 (e.g. 6 * 10^6) -> time = (k/m) * 10^14
    m = random.choice([4, 5, 6])
    ratio = random.choice([10, 12, 15])
    k = m * ratio
    exp_M = 20
    exp_C = 6
    exp_T = exp_M - exp_C
    noidungcauhoi = "Một hành tinh giả định có khối lượng khoảng $%s \\cdot 10^{%s}$ tấn. Một ngôi sao mỗi giây tiêu thụ khoảng $%s \\cdot 10^{%s}$ tấn khí hydrogen. Xét tính đúng, sai của các phát biểu sau:" % (k, exp_M, m, exp_C)

    list_nb_da_1 = [
        "\\True Lũy thừa $10^{%s}$ viết dưới dạng số tự nhiên gồm chữ số $1$ và $%s$ chữ số $0$ theo sau" % (exp_C, exp_C),
        "Lũy thừa $10^{%s}$ có giá trị bằng $60$" % exp_C,
    ]
    loigiai_nb_1 = "Ta có $10^{%s} = 1\\,000\\,000$ (gồm chữ số $1$ và $%s$ chữ số $0$)." % (exp_C, exp_C)

    list_th_da_1 = [
        "\\True Kết quả phép chia $10^{%s} : 10^{%s}$ bằng $10^{%s}$" % (exp_M, exp_C, exp_T),
        "Kết quả phép chia $10^{%s} : 10^{%s}$ bằng $10^{%s}$" % (exp_M, exp_C, exp_M + exp_C),
    ]
    loigiai_th_1 = "Khi chia hai lũy thừa cùng cơ số $10$, ta trừ các số mũ: $10^{%s - %s} = 10^{%s}$." % (exp_M, exp_C, exp_T)

    list_vd_da_1 = [
        "\\True Thời gian để ngôi sao tiêu thụ lượng khí hydrogen bằng khối lượng hành tinh trên là $%s \\cdot 10^{%s}$ giây" % (ratio, exp_T),
        "Thời gian để ngôi sao tiêu thụ lượng khí hydrogen đó là $%s \\cdot 10^{%s}$ giây" % (ratio, exp_T - 1),
    ]
    loigiai_vd_1 = "Thời gian cần tìm là: $(%s \\cdot 10^{%s}) : (%s \\cdot 10^{%s}) = (%s : %s) \\cdot (10^{%s} : 10^{%s}) = %s \\cdot 10^{%s}$ (giây)." % (k, exp_M, m, exp_C, k, m, exp_M, exp_C, ratio, exp_T)

    # Also write ratio*10^14 cleanly if ratio=10 -> 10^15
    if ratio == 10:
        vdc_true = "\\True Số $%s \\cdot 10^{%s}$ có thể viết gọn thành một lũy thừa của $10$ là $10^{%s}$" % (ratio, exp_T, exp_T + 1)
        loigiai_vdc_1 = "Ta có $10 \\cdot 10^{%s} = 10^{1 + %s} = 10^{%s}$." % (exp_T, exp_T, exp_T + 1)
    else:
        vdc_true = "\\True Trong $10$ giây, ngôi sao tiêu thụ được lượng khí hydrogen là $%s \\cdot 10^{%s}$ tấn" % (m, exp_C + 1)
        loigiai_vdc_1 = "Trong $10$ giây, lượng khí tiêu thụ là $10 \\cdot (%s \\cdot 10^{%s}) = %s \\cdot 10^{%s}$ tấn." % (m, exp_C, m, exp_C + 1)
    list_vdc_da_1 = [
        vdc_true,
        "Khối lượng hành tinh viết thành $%s \\cdot 10^{%s}$ tấn" % (k * 10, exp_M),
    ]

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
