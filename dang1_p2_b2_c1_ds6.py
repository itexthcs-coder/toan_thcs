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

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang1_p2_b2_c1_ds6(self):
    # Số gồm 4 lớp: lớp tỉ (2 hoặc 3 chữ số), lớp triệu, lớp nghìn, lớp đơn vị
    a_ti = random.choice([12, 23, 34, 45])
    # Chọn các chữ số 0 có mặt ở hàng chục triệu hoặc hàng trăm nghìn
    b1, b2 = random.sample([1, 2, 5, 6, 7, 8, 9], 2)
    c1, c2, c3 = random.sample([1, 2, 3, 4, 6, 8, 9], 3)
    d1, d2, d3 = random.sample([1, 3, 4, 5, 7, 8, 9], 3)
    s_ti = str(a_ti)
    s_tr = '%s0%s' % (b1, b2)
    s_ng = '%s%s%s' % (c1, c2, c3)
    s_dv = '%s%s%s' % (d1, d2, d3)
    num_tex = '%s\\,%s\\,%s\\,%s' % (s_ti, s_tr, s_ng, s_dv)
    chuc_ti = a_ti // 10
    ti = a_ti % 10

    noidungcauhoi = ('Cho số tự nhiên có $11$ chữ số được viết trong hệ thập phân là $%s$. Xét tính đúng sai của các phát biểu sau:' % num_tex)

    list_nb_da_1 = [
        '\\True Số đã cho gồm $4$ lớp: lớp đơn vị, lớp nghìn, lớp triệu và lớp tỉ',
        'Số đã cho chỉ gồm $3$ lớp: lớp đơn vị, lớp nghìn và lớp triệu',
    ]
    loigiai_nb_1 = ('Tách nhóm $3$ chữ số từ phải sang trái của $%s$, ta thấy có $4$ lớp là lớp đơn vị ($%s$), lớp nghìn ($%s$), lớp triệu ($%s$) và lớp tỉ ($%s$).' % (num_tex, s_dv, s_ng, s_tr, s_ti))

    list_th_da_1 = [
        '\\True Chữ số $%s$ đầu tiên ở bên trái thuộc hàng chục tỉ và có giá trị là $%s\\,000\\,000\\,000$' % (chuc_ti, chuc_ti * 10),
        'Chữ số $%s$ đầu tiên ở bên trái thuộc hàng tỉ' % chuc_ti,
    ]
    loigiai_th_1 = ('Trong lớp tỉ ($%s$), chữ số $%s$ đứng ở hàng chục tỉ nên có giá trị bằng $%s \\cdot 10\\,000\\,000\\,000 = %s\\,000\\,000\\,000$.' % (s_ti, chuc_ti, chuc_ti, chuc_ti * 10))

    list_vd_da_1 = [
        '\\True Chữ số $0$ đứng ở hàng chục triệu và có giá trị bằng $0$',
        'Chữ số $0$ đứng ở hàng trăm triệu',
    ]
    loigiai_vd_1 = ('Trong lớp triệu ($%s$), chữ số $%s$ ở hàng trăm triệu, chữ số $0$ ở hàng chục triệu (giá trị bằng $0$) và chữ số $%s$ ở hàng triệu.' % (s_tr, b1, b2))

    list_vdc_da_1 = [
        '\\True Các chữ số thuộc lớp nghìn là $%s; %s; %s$ và chữ số $%s$ có giá trị gấp $10$ lần chữ số $%s$ đứng ngay sau nó' % (c1, c2, c3, c1, c2) if c1 == c2 + 100 else '\\True Các chữ số thuộc lớp nghìn là $%s; %s; %s$, trong đó chữ số $%s$ ở hàng trăm nghìn có giá trị $%s$' % (c1, c2, c3, c1, fmt_int_space(c1 * 100000)),
        'Các chữ số thuộc lớp nghìn là $%s$' % s_dv,
    ]
    loigiai_vdc_1 = ('Lớp nghìn của số đã cho là nhóm $%s$, gồm chữ số $%s$ ở hàng trăm nghìn (giá trị $%s$), $%s$ ở hàng chục nghìn và $%s$ ở hàng nghìn.' % (s_ng, c1, fmt_int_space(c1 * 100000), c2, c3))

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
