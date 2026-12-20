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

def bt_dang5_p2_b1_c1_ds6(self):
    k = random.choice([3, 4, 5, 6])
    include_zero = random.choice([True, False])
    if include_zero:
        a = 0
        b = k * 4 + random.randint(1, k - 1)
        elems = [k * i for i in range(0, 5)]
    else:
        a = random.randint(1, k - 1)
        b = k * 4
        elems = [k * i for i in range(1, 5)]
    s_elems = '; '.join(str(v) for v in elems)
    cnt = len(elems)
    non_mul = k * 2 + 1

    noidungcauhoi = ('Cho tập hợp $U = \\{x \\in \\mathbb{N} \\mid %s \\le x \\le %s \\text{ và } x \\text{ chia hết cho } %s\\}$. Xét tính đúng sai của các phát biểu sau:' % (a, b, k))

    list_nb_da_1 = [
        '\\True Số $%s \\in U$ và số $%s \\notin U$' % (elems[1], non_mul),
        'Số $%s \\in U$' % non_mul,
    ]
    loigiai_nb_1 = ('Số $%s$ thỏa mãn $%s \\le %s \\le %s$ và chia hết cho $%s$ nên $%s \\in U$; còn $%s$ không chia hết cho $%s$ nên $%s \\notin U$.' % (elems[1], a, elems[1], b, k, elems[1], non_mul, k, non_mul))

    list_th_da_1 = [
        '\\True Dạng liệt kê phần tử của tập hợp $U$ là $U = \\{%s\\}$' % s_elems,
        'Dạng liệt kê phần tử của tập hợp $U$ là $U = \\{%s\\}$' % ('; '.join(str(v) for v in elems[1:])),
    ]
    loigiai_th_1 = ('Các số tự nhiên từ $%s$ đến $%s$ chia hết cho $%s$ là $%s$. Vậy $U = \\{%s\\}$.' % (a, b, k, ', '.join(str(v) for v in elems), s_elems))

    list_vd_da_1 = [
        '\\True Tập hợp $U$ có tất cả $%s$ phần tử và phần tử lớn nhất là $%s$' % (cnt, elems[-1]),
        'Tập hợp $U$ có $%s$ phần tử' % (cnt + 1),
    ]
    loigiai_vd_1 = ('Từ danh sách $\\{%s\\}$, tập $U$ có đúng $%s$ phần tử, phần tử lớn nhất là $%s$.' % (s_elems, cnt, elems[-1]))

    if include_zero:
        list_vdc_da_1 = [
            '\\True Có một phần tử của tập hợp $U$ không thuộc $\\mathbb{N}^*$',
            'Mọi phần tử của tập hợp $U$ đều thuộc $\\mathbb{N}^*$',
        ]
        loigiai_vdc_1 = ('Vì $0 \\in U$ và $0 \\notin \\mathbb{N}^*$ nên có một phần tử của $U$ (là số $0$) không thuộc $\\mathbb{N}^*$.')
    else:
        list_vdc_da_1 = [
            '\\True Mọi phần tử của tập hợp $U$ đều thuộc $\\mathbb{N}^*$',
            'Số $0$ là một phần tử của tập hợp $U$',
        ]
        loigiai_vdc_1 = ('Vì mọi phần tử của $U$ đều nằm trong đoạn từ $%s$ đến $%s$ (lớn hơn $0$) nên mọi phần tử của $U$ đều thuộc $\\mathbb{N}^*$.' % (a, b))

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
