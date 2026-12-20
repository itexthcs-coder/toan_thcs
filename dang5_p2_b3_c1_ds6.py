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

def bt_dang5_p2_b3_c1_ds6(self):
    # n và m sao cho (n-1, n, n+1) và (m-1, m, m+1) rời nhau (m >= n + 3)
    n = random.choice([3529, 4120, 5218])
    m = n + random.choice([3, 4])
    six = sorted([n - 1, n, n + 1, m - 1, m, m + 1])
    six_uniq = sorted(list(set(six)))
    # Với m = n + 3 thì tất cả 6 số tạo thành 6 số tự nhiên liên tiếp!
    # Với m = n + 4 thì có khoảng hở giữa n+1 và m-1!
    is_consec6 = (m == n + 3)

    noidungcauhoi = ('Cho hai số tự nhiên là $%s$ và $%s$. Ta viết thêm số liền trước và số liền sau của mỗi số đó để được sáu số tự nhiên.' % (fmt_int_space(m), fmt_int_space(n)))

    list_nb_da_1 = [
        '\\True Số liền trước và số liền sau của $%s$ lần lượt là $%s$ và $%s$' % (fmt_int_space(n), fmt_int_space(n - 1), fmt_int_space(n + 1)),
        'Số liền sau của $%s$ là $%s$' % (fmt_int_space(m), fmt_int_space(m - 1)),
    ]
    loigiai_nb_1 = ('Số liền trước của $%s$ là $%s$ và số liền sau là $%s$.' % (fmt_int_space(n), fmt_int_space(n - 1), fmt_int_space(n + 1)))

    list_th_da_1 = [
        '\\True Số nhỏ nhất trong sáu số đó là $%s$ và số lớn nhất là $%s$' % (fmt_int_space(n - 1), fmt_int_space(m + 1)),
        'Số lớn nhất trong sáu số đó là $%s$' % fmt_int_space(m),
    ]
    loigiai_th_1 = ('Số nhỏ nhất là số liền trước của $%s$, tức $%s$; số lớn nhất là số liền sau của $%s$, tức $%s$.' % (fmt_int_space(n), fmt_int_space(n - 1), fmt_int_space(m), fmt_int_space(m + 1)))

    list_vd_da_1 = [
        '\\True Cả sáu số thu được đều đôi một khác nhau (không có hai số nào bằng nhau)',
        'Trong sáu số thu được có hai số trùng nhau',
    ]
    loigiai_vd_1 = ('Hai nhóm là $\\{%s; %s; %s\\}$ và $\\{%s; %s; %s\\}$ hoàn toàn không có phần tử chung nên cả sáu số đều đôi một khác nhau.' % (fmt_int_space(n - 1), fmt_int_space(n), fmt_int_space(n + 1), fmt_int_space(m - 1), fmt_int_space(m), fmt_int_space(m + 1)))

    if is_consec6:
        list_vdc_da_1 = [
            '\\True Khi sắp xếp từ bé đến lớn, sáu số đó tạo thành sáu số tự nhiên liên tiếp',
            'Khi sắp xếp từ bé đến lớn, có một số tự nhiên nằm giữa $%s$ và $%s$ bị thiếu' % (fmt_int_space(n + 1), fmt_int_space(m - 1)),
        ]
        loigiai_vdc_1 = ('Sắp xếp theo thứ tự tăng dần ta được $%s < %s < %s < %s < %s < %s$ — chính là $6$ số tự nhiên liên tiếp.' % tuple(fmt_int_space(v) for v in six_uniq))
    else:
        missing = n + 2
        list_vdc_da_1 = [
            '\\True Giữa số liền sau của $%s$ và số liền trước của $%s$ còn có đúng $1$ số tự nhiên là $%s$' % (fmt_int_space(n), fmt_int_space(m), fmt_int_space(missing)),
            'Khi sắp xếp từ bé đến lớn, sáu số đó tạo thành sáu số tự nhiên liên tiếp',
        ]
        loigiai_vdc_1 = ('Vì $%s = %s + 2$ nên giữa $%s$ và $%s$ còn có số tự nhiên $%s$.' % (fmt_int_space(m - 1), fmt_int_space(n + 1), fmt_int_space(n + 1), fmt_int_space(m - 1), fmt_int_space(missing)))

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
