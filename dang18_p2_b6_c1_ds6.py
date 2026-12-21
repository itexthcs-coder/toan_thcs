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

def bt_dang18_p2_b6_c1_ds6(self):
    c = random.choice([20, 25, 30])
    e = 5
    per_min = c * 60
    # 25 * 60 = 1500 = 15 * 10^2 -> 15 * 10^7; 20 * 60 = 1200 = 12 * 10^2; 30 * 60 = 1800 = 18 * 10^2
    per_hour = c * 3600
    # 25 * 3600 = 90 000 = 9 * 10^4 -> 9 * 10^9
    # 20 * 3600 = 72 000 = 72 * 10^3 -> 72 * 10^8
    # 30 * 3600 = 108 000 = 108 * 10^3 -> 108 * 10^8
    if c == 25:
        hour_str = "9 \\cdot 10^9"
    elif c == 20:
        hour_str = "72 \\cdot 10^8"
    else:
        hour_str = "108 \\cdot 10^8"

    noidungcauhoi = "Theo các nhà khoa học, mỗi giây cơ thể con người trung bình tạo ra khoảng $%s \\cdot 10^{%s}$ tế bào hồng cầu. Xét tính đúng, sai của các phát biểu sau:" % (c, e)

    list_nb_da_1 = [
        "\\True Số tế bào hồng cầu tạo ra mỗi giây bằng $%s$ tế bào" % fmt_int_space(c * (10 ** e)),
        "Số tế bào hồng cầu tạo ra mỗi giây bằng $%s$ tế bào" % fmt_int_space(c * (10 ** (e - 1))),
    ]
    loigiai_nb_1 = "Ta có $%s \\cdot 10^5 = %s \\cdot 100\\,000 = %s$ (tế bào)." % (c, c, fmt_int_space(c * 100000))

    list_th_da_1 = [
        "\\True Trong $1$ phút ($60$ giây), cơ thể tạo ra khoảng $%s \\cdot 10^7$ tế bào hồng cầu" % (per_min // 100),
        "Trong $1$ phút ($60$ giây), cơ thể tạo ra khoảng $%s \\cdot 10^6$ tế bào hồng cầu" % (per_min // 100),
    ]
    loigiai_th_1 = "Trong $60$ giây tạo ra: $60 \\cdot %s \\cdot 10^5 = %s \\cdot 10^5 = %s \\cdot 10^2 \\cdot 10^5 = %s \\cdot 10^7$ (tế bào)." % (c, per_min, per_min // 100, per_min // 100)

    list_vd_da_1 = [
        "\\True Trong $1$ giờ ($3\\,600$ giây), cơ thể tạo ra khoảng $%s$ tế bào hồng cầu" % hour_str,
        "Trong $1$ giờ, số tế bào hồng cầu tạo ra là $%s \\cdot 10^5$ tế bào" % (c * 60),
    ]
    loigiai_vd_1 = "Vì $1$ giờ $= 3\\,600$ giây nên số tế bào tạo ra là $3\\,600 \\cdot %s \\cdot 10^5 = %s \\cdot 10^5 = %s$ (tế bào)." % (c, fmt_int_space(per_hour), hour_str)

    list_vdc_da_1 = [
        "\\True Trong $10$ giây, cơ thể tạo ra khoảng $%s \\cdot 10^6$ tế bào hồng cầu" % c,
        "Trong $100$ giây, cơ thể tạo ra khoảng $%s \\cdot 10^6$ tế bào hồng cầu" % c,
    ]
    loigiai_vdc_1 = "Trong $10$ giây tạo ra $10 \\cdot %s \\cdot 10^5 = %s \\cdot 10^6$ tế bào (còn trong $100$ giây là $%s \\cdot 10^7$ tế bào)." % (c, c, c)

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
