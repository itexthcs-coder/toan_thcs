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

def bt_dang19_p2_b3_c1_ds6(self):
    # 4 bạn: An, Bình, Chi, Dũng với thời gian (giây) khác nhau là số tự nhiên từ 14..22
    times = random.sample(range(14, 23), 4)
    while max(times) - min(times) == 3:
        times = random.sample(range(14, 23), 4)
    t_an, t_binh, t_chi, t_dung = times
    pairs = sorted([(t_an, 'An'), (t_binh, 'Bình'), (t_chi, 'Chi'), (t_dung, 'Dũng')])
    first_t, first_n = pairs[0]
    last_t, last_n = pairs[-1]

    noidungcauhoi = ('Trong hội khỏe Phù Đổng môn chạy $100\\text{ m}$, thời gian hoàn thành đường chạy của bốn bạn An, Bình, Chi, Dũng lần lượt là $%s\\text{ giây}$, $%s\\text{ giây}$, $%s\\text{ giây}$ và $%s\\text{ giây}$ (thời gian chạy càng ít thì thành tích càng cao).' % (t_an, t_binh, t_chi, t_dung))

    list_nb_da_1 = [
        '\\True Thời gian chạy ít nhất là $%s\\text{ giây}$ nên bạn %s về đích đầu tiên (hạng nhất)' % (first_t, first_n),
        'Bạn %s có thời gian nhiều nhất ($%s\\text{ giây}$) nên về đích đầu tiên' % (last_n, last_t),
    ]
    loigiai_nb_1 = ('Thời gian chạy càng nhỏ thì chạy càng nhanh; vì $%s\\text{ giây}$ là nhỏ nhất nên bạn %s về nhất.' % (first_t, first_n))

    list_th_da_1 = [
        '\\True Bạn %s về đích sau cùng với thời gian $%s\\text{ giây}$' % (last_n, last_t),
        'Bạn %s về đích nhanh hơn bạn %s' % (last_n, first_n),
    ]
    loigiai_th_1 = ('Thời gian lớn nhất là $%s\\text{ giây}$ của bạn %s, nên %s về đích sau cùng.' % (last_t, last_n, last_n))

    list_vd_da_1 = [
        '\\True Thứ tự về đích từ nhất đến tư là: %s, %s, %s, %s' % (pairs[0][1], pairs[1][1], pairs[2][1], pairs[3][1]),
        'Bạn %s về đích ngay trước bạn %s' % (pairs[2][1], pairs[1][1]),
    ]
    loigiai_vd_1 = ('Sắp xếp thời gian tăng dần: $%s < %s < %s < %s$, nên thứ tự về đích từ nhất đến tư là %s, %s, %s, %s.' % (pairs[0][0], pairs[1][0], pairs[2][0], pairs[3][0], pairs[0][1], pairs[1][1], pairs[2][1], pairs[3][1]))

    list_vdc_da_1 = [
        '\\True Hiệu thời gian giữa bạn về cuối và bạn về đầu là $%s\\text{ giây}$' % (last_t - first_t),
        'Thời gian của bốn bạn là bốn số tự nhiên liên tiếp',
    ]
    loigiai_vdc_1 = ('Chênh lệch thời gian giữa bạn về cuối (%s) và bạn về đầu (%s) là $%s - %s = %s\\text{ giây}$.' % (last_n, first_n, last_t, first_t, last_t - first_t))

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
