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

def bt_dang16_p2_b2_c1_ds6(self):
    a = random.randint(2, 7)
    b = random.randint(1, 9)
    c = random.randint(1, 9)
    tong_tien = a * 100 + b * 10 + c
    tong_to = a + b + c

    noidungcauhoi = ('Bác Hoa đi chợ và chỉ mang ba loại tiền có mệnh giá $1\\text{ nghìn}$ ($1\\,000$ đồng), $10\\text{ nghìn}$ ($10\\,000$ đồng) và $100\\text{ nghìn}$ ($100\\,000$ đồng), mỗi loại không quá $9$ tờ. Tổng số tiền bác phải trả là $%s$ nghìn đồng và người bán không phải trả lại tiền thừa.' % tong_tien)

    list_nb_da_1 = [
        '\\True Biểu diễn số $%s$ thành tổng giá trị các chữ số là $(%s \\cdot 100) + (%s \\cdot 10) + %s$' % (tong_tien, a, b, c),
        'Chữ số $%s$ trong số $%s$ có giá trị bằng $%s$ chục' % (a, tong_tien, a),
    ]
    loigiai_nb_1 = ('Số $%s$ có $%s$ ở hàng trăm, $%s$ ở hàng chục, $%s$ ở hàng đơn vị nên $%s = (%s \\cdot 100) + (%s \\cdot 10) + %s$.' % (tong_tien, a, b, c, tong_tien, a, b, c))

    list_th_da_1 = [
        '\\True Bác Hoa phải trả đúng $%s$ tờ loại $100\\text{ nghìn}$ đồng và $%s$ tờ loại $10\\text{ nghìn}$ đồng' % (a, b),
        'Bác Hoa phải trả $%s$ tờ loại $100\\text{ nghìn}$ đồng' % b,
    ]
    loigiai_th_1 = ('Vì mỗi loại không quá $9$ tờ nên số tờ $100\\text{ nghìn}$, $10\\text{ nghìn}$, $1\\text{ nghìn}$ lần lượt ứng đúng với chữ số hàng trăm ($%s$), hàng chục ($%s$) và hàng đơn vị ($%s$) của $%s$.' % (a, b, c, tong_tien))

    list_vd_da_1 = [
        '\\True Tổng số tờ tiền cả ba loại mà bác Hoa đã dùng để trả vừa đủ là $%s$ tờ' % tong_to,
        'Tổng số tờ tiền bác Hoa đã dùng là $%s$ tờ' % (tong_to + 2),
    ]
    loigiai_vd_1 = ('Tổng số tờ tiền bác Hoa đã trả là $%s + %s + %s = %s$ (tờ).' % (a, b, c, tong_to))

    list_vdc_da_1 = [
        '\\True Nếu bác Hoa mua thêm một món hàng nữa trị giá $10$ nghìn đồng (tổng tiền thành $%s$ nghìn đồng) thì tổng số tờ tiền phải trả tăng thêm $1$ tờ loại $10$ nghìn đồng' % (tong_tien + 10) if b < 9 else '\\True Tổng số tiền bác trả nếu tính theo đơn vị đồng là $%s$ đồng' % fmt_int_space(tong_tien * 1000),
        'Với số tiền $%s$ nghìn đồng, bác Hoa chỉ cần dùng hai loại tiền $100\\text{ nghìn}$ và $10\\text{ nghìn}$ (vì không có tờ $1\\text{ nghìn}$)' % tong_tien,
    ]
    if b < 9:
        loigiai_vdc_1 = ('Khi tổng tiền tăng thêm $10$ nghìn thành $%s$ nghìn đồng (hàng chục tăng từ $%s$ lên $%s$), bác cần trả thêm $1$ tờ loại $10\\text{ nghìn}$ đồng; còn ở mức $%s$ nghìn bác vẫn phải dùng $%s$ tờ $1\\text{ nghìn}$.' % (tong_tien + 10, b, b + 1, tong_tien, c))
    else:
        loigiai_vdc_1 = ('Đổi sang đồng: $%s$ nghìn đồng $= %s$ đồng. Ở hàng đơn vị là $%s \\neq 0$ nên bác bắt buộc phải dùng $%s$ tờ $1\\text{ nghìn}$ đồng.' % (tong_tien, fmt_int_space(tong_tien * 1000), c, c))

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
