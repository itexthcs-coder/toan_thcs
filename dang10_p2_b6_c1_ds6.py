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

def bt_dang10_p2_b6_c1_ds6(self):
    # Compare 4^6 vs 8^4 (equal: 2^12), and 2^7 vs 3^4 (128 > 81), and 9^3 vs 27^2 (729 = 729)
    cases = [
        ("4^3", "8^2", "2^6", "2^6", 64, 64, "="),
        ("4^4", "8^3", "2^8", "2^9", 256, 512, "<"),
        ("9^3", "27^2", "3^6", "3^6", 729, 729, "="),
        ("25^2", "5^5", "5^4", "5^5", 625, 3125, "<"),
    ]
    e1, e2, p1, p2, v1, v2, sign = random.choice(cases)
    noidungcauhoi = "So sánh hai lũy thừa $A = %s$ và $B = %s$. Xét tính đúng, sai của các khẳng định sau:" % (e1, e2)

    base = p1.split("^")[0]
    list_nb_da_1 = [
        "\\True Đưa về cùng cơ số $%s$, ta viết được $A = %s$ và $B = %s$" % (base, p1, p2),
        "Hai lũy thừa $A$ và $B$ không thể viết cùng về cơ số $%s$" % base,
    ]
    loigiai_nb_1 = "Phân tích cơ số về lũy thừa của $%s$, ta có $A = %s$ và $B = %s$." % (base, p1, p2)

    if sign == "=":
        list_th_da_1 = [
            "\\True Giá trị của hai lũy thừa bằng nhau ($A = B = %s$)" % v1,
            "Lũy thừa $A$ lớn hơn lũy thừa $B$",
        ]
        loigiai_th_1 = "Ta có $A = %s = %s$ và $B = %s = %s$, nên $A = B$." % (p1, v1, p2, v2)
        list_vd_da_1 = [
            "\\True Thương $A : B$ có giá trị bằng $1$",
            "Hiệu $B - A$ lớn hơn $0$",
        ]
        loigiai_vd_1 = "Vì $A = B$ nên $A : B = 1$ và $B - A = 0$."
        list_vdc_da_1 = [
            "\\True Tổng $A + B$ bằng $2 \\cdot %s = %s$" % (v1, 2 * v1),
            "Giá trị của $A$ chia hết cho $%s^7$" % base,
        ]
        loigiai_vdc_1 = "Ta có $A + B = %s + %s = %s$." % (v1, v2, 2 * v1)
    else:
        list_th_da_1 = [
            "\\True So sánh hai lũy thừa, ta có $A < B$ (vì $%s < %s$)" % (p1, p2),
            "So sánh hai lũy thừa, ta có $A > B$",
        ]
        loigiai_th_1 = "Vì $A = %s = %s$ và $B = %s = %s$ nên $A < B$." % (p1, v1, p2, v2)
        list_vd_da_1 = [
            "\\True Giá trị cụ thể của hiệu $B - A$ bằng $%s$" % fmt_int_space(v2 - v1),
            "Giá trị của $B$ gấp $%s$ lần giá trị của $A$" % (int(base) * 2),
        ]
        loigiai_vd_1 = "Ta có $B - A = %s - %s = %s$ (và $B : A = %s$)." % (fmt_int_space(v2), v1, fmt_int_space(v2 - v1), base)
        list_vdc_da_1 = [
            "\\True Thương $B : A$ bằng đúng cơ số chung $%s$" % base,
            "Thương $B : A$ bằng $1$",
        ]
        loigiai_vdc_1 = "Ta có $B : A = %s : %s = %s$." % (p2, p1, base)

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
