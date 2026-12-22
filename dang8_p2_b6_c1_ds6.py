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

def bt_dang8_p2_b6_c1_ds6(self):
    k_a, k_b, k_c = random.sample([4, 5, 6, 7, 8, 9], 3)

    def rep_str(k):
        return fmt_int_space(int('1' * k))

    def rep_sq_str(k):
        return fmt_int_space(int('1' * k) ** 2)

    def sum_expr(k):
        seq = list(range(1, k + 1)) + list(range(k - 1, 0, -1))
        return ' + '.join(str(d) for d in seq)

    r_a, sq_a = rep_str(k_a), rep_sq_str(k_a)
    r_b, sq_b = rep_str(k_b), rep_sq_str(k_b)
    r_c, sq_c = rep_str(k_c), rep_sq_str(k_c)
    wrong_sq_a = fmt_int_space(int('1' * k_a) ** 2 + 111)
    wrong_mid_c = k_c - 1 if k_c == 9 else k_c + 1
    dig_a = 2 * k_a - 1
    dig_b = 2 * k_b

    noidungcauhoi = random.choice([
        "Xét bảng bình phương của các số gồm toàn chữ số $1$: $1^2 = 1$; $11^2 = 121$; $111^2 = 12\\,321$. Xét tính đúng, sai của các khẳng định sau:",
        "Cho quy luật bình phương các số gồm toàn chữ số $1$: $11^2 = 121$; $111^2 = 12\\,321$. Xét tính đúng, sai của các khẳng định sau:",
        "Quan sát các phép tính bình phương sau: $1^2 = 1$; $11^2 = 121$; $111^2 = 12\\,321$. Xét tính đúng, sai của các khẳng định dưới đây:"
    ])

    list_nb_da_1 = [
        "\\True Kết quả của phép tính $%s^2$ là $%s$" % (r_a, sq_a),
        "Kết quả của phép tính $%s^2$ là $%s$" % (r_a, wrong_sq_a),
    ]
    loigiai_nb_1 = "Thực hiện nhân $%s \\cdot %s = %s$ (đối xứng tăng dần từ $1$ đến $%s$ rồi giảm về $1$)." % (r_a, r_a, sq_a, k_a)

    list_th_da_1 = [
        "\\True Số $%s^2 = %s$ có $%s$ chữ số và tổng các chữ số của nó bằng $%s^2 = %s$" % (r_b, sq_b, dig_b - 1, k_b, k_b * k_b),
        "Tổng các chữ số của $%s^2$ bằng $%s$" % (r_b, 2 * k_b),
    ]
    loigiai_th_1 = "Tổng các chữ số của $%s$ là $%s = %s = %s^2$." % (sq_b, sum_expr(k_b), k_b * k_b, k_b)

    list_vd_da_1 = [
        "\\True Dự đoán theo quy luật, bình phương của số gồm $%s$ chữ số $1$ là $%s^2 = %s$" % (k_c, r_c, sq_c),
        "Số $%s^2$ có chữ số chính giữa là $%s$" % (r_c, wrong_mid_c),
    ]
    loigiai_vd_1 = "Số $%s$ có $%s$ chữ số $1$ nên $%s^2 = %s$ (chữ số chính giữa là $%s$)." % (r_c, k_c, r_c, sq_c, k_c)

    list_vdc_da_1 = [
        "\\True Theo quy luật trên, tổng các chữ số của $%s^2$ bằng $%s = %s^2$" % (r_a, k_a * k_a, k_a),
        "Số lượng chữ số của $%s^2$ là $%s$ chữ số" % (r_a, 2 * k_a),
    ]
    loigiai_vdc_1 = "Tổng các chữ số của $%s$ là $%s = %s = %s^2$; số này có $2 \\cdot %s - 1 = %s$ chữ số." % (sq_a, sum_expr(k_a), k_a * k_a, k_a, k_a, dig_a)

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
