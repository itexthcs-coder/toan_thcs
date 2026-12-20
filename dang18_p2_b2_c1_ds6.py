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

def bt_dang18_p2_b2_c1_ds6(self):
    # Chọn giờ đúng trên đồng hồ (kim phút chỉ XII, kim giờ chỉ 4, 8, 9, hoặc 10)
    gio_cfg = random.choice([
        (4, 'IV', 120, '0,0', '0.9,-0.5'),
        (9, 'IX', 180, '0,0', '-1.1,0'),
        (8, 'VIII', 210, '0,0', '-0.95,-0.55'),
    ])
    gio, gio_rom, angle_deg, _, hand_end = gio_cfg

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (2.2);\n'
        '\\node at (90:1.75) {XII};\n'
        '\\node at (60:1.75) {I};\n'
        '\\node at (30:1.75) {II};\n'
        '\\node at (0:1.75) {III};\n'
        '\\node at (-30:1.75) {IV};\n'
        '\\node at (-60:1.75) {V};\n'
        '\\node at (-90:1.75) {VI};\n'
        '\\node at (-120:1.75) {VII};\n'
        '\\node at (-150:1.75) {VIII};\n'
        '\\node at (180:1.75) {IX};\n'
        '\\node at (150:1.75) {X};\n'
        '\\node at (120:1.75) {XI};\n'
        '\\draw[line width=1.2pt, ->] (0,0)--(0,1.4);\n'
        '\\draw[line width=1.6pt, ->] (0,0)--(%s);\n'
        '\\fill (0,0) circle (1.5pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % hand_end
    )

    noidungcauhoi = ('Quan sát chiếc đồng hồ cổ điển ghi số La Mã từ $\\text{I}$ đến $\\text{XII}$ như hình vẽ dưới đây:\n%s' % tikz)

    list_nb_da_1 = [
        '\\True Kim dài (kim phút) đang chỉ vào số $\\text{XII}$ ($12$) và kim ngắn (kim giờ) đang chỉ vào số $\\text{%s}$ ($%s$ giờ đúng)' % (gio_rom, gio),
        'Đồng hồ đang chỉ đúng $%s$ giờ' % (gio + 1 if gio < 12 else 1),
    ]
    loigiai_nb_1 = ('Kim phút chỉ đúng số $\\text{XII}$ ($12$) và kim giờ chỉ vào số $\\text{%s}$ ($%s$) nên đồng hồ đang chỉ đúng $%s$ giờ.' % (gio_rom, gio, gio))

    list_th_da_1 = [
        '\\True Số đối diện trực tiếp với số $\\text{XII}$ ($12$) qua tâm đồng hồ là số $\\text{VI}$ ($6$)',
        'Số đối diện với số $\\text{XII}$ ($12$) qua tâm đồng hồ là số $\\text{IV}$ ($4$)',
    ]
    loigiai_th_1 = ('Trên mặt đồng hồ, vị trí $12$ giờ ($\\text{XII}$) và vị trí $6$ giờ ($\\text{VI}$) nằm thẳng hàng đối diện nhau qua tâm.')

    list_vd_da_1 = [
        '\\True Kể từ số $\\text{I}$ đến số $\\text{XII}$ trên mặt đồng hồ, kí hiệu $\\text{IV}$ biểu diễn số $4$ và kí hiệu $\\text{IX}$ biểu diễn số $9$',
        'Kí hiệu $\\text{IX}$ nằm giữa số $\\text{X}$ và số $\\text{XII}$ trên mặt đồng hồ',
    ]
    loigiai_vd_1 = ('Trên mặt đồng hồ, $\\text{IV}$ ở vị trí $4$ giờ và $\\text{IX}$ ở vị trí $9$ giờ (nằm giữa $\\text{VIII}$ và $\\text{X}$).')

    list_vdc_da_1 = [
        '\\True Tổng giá trị thập phân của tất cả $12$ số La Mã trên mặt đồng hồ bằng $78$',
        'Tổng giá trị của $12$ số La Mã trên mặt đồng hồ bằng $66$',
    ]
    loigiai_vdc_1 = ('Tổng của $12$ số tự nhiên từ $1$ đến $12$ là $1 + 2 + \\dots + 12 = \\dfrac{(1 + 12) \\cdot 12}{2} = 78$.')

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
